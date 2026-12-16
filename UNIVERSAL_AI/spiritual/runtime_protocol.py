"""Portable contract for a bounded, offline local-model runtime.

This is an interface and validation layer, not a model implementation. A concrete
Android/NNAPI/LiteRT/CPU backend must enforce the declared limits itself.
"""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from typing import Callable, Protocol


@dataclass(frozen=True)
class RuntimeDescriptor:
    runtime_id: str
    model_id: str
    artifact_path: str
    artifact_sha256: str
    licence_id: str
    supported_tasks: tuple[str, ...]
    max_context_tokens: int
    max_output_tokens: int
    max_resident_memory_bytes: int
    network_access: bool = False
    supports_streaming: bool = False


@dataclass(frozen=True)
class InferenceRequest:
    request_id: str
    task: str
    system_prompt: str
    user_prompt: str
    max_output_tokens: int
    context_tokens: int
    temperature: float = 0.0
    seed: int | None = None


@dataclass(frozen=True)
class InferenceResult:
    request_id: str
    text: str
    prompt_tokens: int
    generated_tokens: int
    latency_ms: float
    peak_memory_bytes: int
    finish_reason: str


class CancellationToken:
    """Small cooperative cancellation primitive owned by the caller."""

    def __init__(self) -> None:
        self._cancelled = False

    def cancel(self) -> None:
        self._cancelled = True

    @property
    def cancelled(self) -> bool:
        return self._cancelled


TokenCallback = Callable[[str], None]


class LocalInferenceRuntime(Protocol):
    """Backend contract. Implementations must keep prompts and weights local."""

    @property
    def descriptor(self) -> RuntimeDescriptor: ...

    def generate(
        self,
        request: InferenceRequest,
        *,
        on_token: TokenCallback | None = None,
        cancellation: CancellationToken | None = None,
    ) -> InferenceResult: ...


def validate_descriptor(descriptor: RuntimeDescriptor) -> None:
    required_strings = (
        descriptor.runtime_id, descriptor.model_id, descriptor.artifact_path,
        descriptor.artifact_sha256, descriptor.licence_id,
    )
    if any(not isinstance(value, str) or not value.strip() for value in required_strings):
        raise ValueError("Runtime descriptor identity, local artifact and licence fields are required")
    artifact = Path(descriptor.artifact_path)
    if not artifact.is_absolute():
        raise ValueError("Model artifact path must be an absolute local path")
    if len(descriptor.artifact_sha256) != 64 or any(ch not in "0123456789abcdefABCDEF" for ch in descriptor.artifact_sha256):
        raise ValueError("artifact_sha256 must be a 64-character hexadecimal SHA-256")
    if descriptor.network_access:
        raise ValueError("Network-enabled inference runtimes are not accepted")
    if not descriptor.supported_tasks or any(not task.strip() for task in descriptor.supported_tasks):
        raise ValueError("At least one non-empty supported task is required")
    for name, value in (
        ("max_context_tokens", descriptor.max_context_tokens),
        ("max_output_tokens", descriptor.max_output_tokens),
        ("max_resident_memory_bytes", descriptor.max_resident_memory_bytes),
    ):
        if not isinstance(value, int) or isinstance(value, bool) or value <= 0:
            raise ValueError(f"{name} must be a positive integer")


def validate_request(request: InferenceRequest, descriptor: RuntimeDescriptor) -> None:
    validate_descriptor(descriptor)
    if not isinstance(request.request_id, str) or not request.request_id.strip():
        raise ValueError("request_id must be non-empty")
    if request.task not in descriptor.supported_tasks:
        raise ValueError(f"Unsupported task: {request.task}")
    if not request.system_prompt.strip() or not request.user_prompt.strip():
        raise ValueError("System and user prompts must be non-empty")
    if not 1 <= request.max_output_tokens <= descriptor.max_output_tokens:
        raise ValueError("Requested output tokens exceed the runtime limit")
    if not 1 <= request.context_tokens <= descriptor.max_context_tokens:
        raise ValueError("Requested context tokens exceed the runtime limit")
    if not isinstance(request.temperature, (int, float)) or isinstance(request.temperature, bool) or not isfinite(request.temperature) or not 0.0 <= request.temperature <= 2.0:
        raise ValueError("temperature must be a finite number between 0 and 2")
    if request.seed is not None and (not isinstance(request.seed, int) or isinstance(request.seed, bool)):
        raise ValueError("seed must be an integer or None")


def validate_result(result: InferenceResult, request: InferenceRequest, descriptor: RuntimeDescriptor) -> None:
    if result.request_id != request.request_id:
        raise ValueError("Runtime result request_id does not match the request")
    if not isinstance(result.text, str) or not result.text.strip():
        raise ValueError("Runtime must return non-empty text")
    for name, value in (
        ("prompt_tokens", result.prompt_tokens),
        ("generated_tokens", result.generated_tokens),
        ("peak_memory_bytes", result.peak_memory_bytes),
    ):
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            raise ValueError(f"{name} must be a non-negative integer")
    if result.generated_tokens > request.max_output_tokens:
        raise ValueError("Runtime generated more tokens than requested")
    if result.peak_memory_bytes > descriptor.max_resident_memory_bytes:
        raise ValueError("Runtime exceeded its declared resident-memory ceiling")
    if not isinstance(result.latency_ms, (int, float)) or isinstance(result.latency_ms, bool) or not isfinite(result.latency_ms) or result.latency_ms < 0:
        raise ValueError("latency_ms must be a finite non-negative number")
    if not isinstance(result.finish_reason, str) or not result.finish_reason.strip():
        raise ValueError("finish_reason must be non-empty")


def run_local_inference(
    runtime: LocalInferenceRuntime,
    request: InferenceRequest,
    *,
    on_token: TokenCallback | None = None,
    cancellation: CancellationToken | None = None,
) -> InferenceResult:
    """Validate the call boundary and verify the backend's returned measurements."""
    descriptor = runtime.descriptor
    validate_request(request, descriptor)
    if on_token is not None and not descriptor.supports_streaming:
        raise ValueError("This runtime does not support token streaming")
    if cancellation is not None and cancellation.cancelled:
        raise RuntimeError("Inference cancelled before execution")
    result = runtime.generate(request, on_token=on_token, cancellation=cancellation)
    validate_result(result, request, descriptor)
    return result
