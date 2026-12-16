"""Grounded spiritual retrieval wired to the explicit local inference protocol."""
from __future__ import annotations

from typing import Any

from .context import build_grounded_context
from .knowledge_store import KnowledgeStore
from .runtime_protocol import InferenceRequest, LocalInferenceRuntime, run_local_inference


def grounded_runtime_response(
    store: KnowledgeStore,
    runtime: LocalInferenceRuntime,
    query: str,
    *,
    request_id: str,
    max_output_tokens: int,
    context_tokens: int,
    teacher: str | None = None,
    limit: int = 5,
    max_context_characters: int = 6000,
    temperature: float = 0.0,
) -> dict[str, Any]:
    """Retrieve attributed evidence and generate only through a validated local runtime."""
    results = store.search(query, limit=limit, teacher=teacher)
    if not results:
        return {
            "status": "insufficient_evidence",
            "answer": "I could not find relevant material in the locally indexed, rights-cleared sources.",
            "citations": [],
            "retrieved_passage_count": 0,
        }
    grounded = build_grounded_context(results, max_characters=max_context_characters)
    if not grounded["citations"]:
        return {
            "status": "insufficient_evidence",
            "answer": "The matching passages exceed the available context budget; no evidence was sent to the model.",
            "citations": [],
            "retrieved_passage_count": len(results),
        }
    prompt = (
        f"Question: {query}\n\n"
        "Use only the evidence below. Cite supported claims with the supplied [n] markers.\n\n"
        f"{grounded['context']}"
    )
    request = InferenceRequest(
        request_id=request_id,
        task="text-generation",
        system_prompt=grounded["system_instructions"],
        user_prompt=prompt,
        max_output_tokens=max_output_tokens,
        context_tokens=context_tokens,
        temperature=temperature,
    )
    result = run_local_inference(runtime, request)
    return {
        "status": "answered",
        "answer": result.text.strip(),
        "citations": grounded["citations"],
        "retrieved_passage_count": len(results),
        "inference": {
            "runtime_id": runtime.descriptor.runtime_id,
            "model_id": runtime.descriptor.model_id,
            "prompt_tokens": result.prompt_tokens,
            "generated_tokens": result.generated_tokens,
            "latency_ms": result.latency_ms,
            "peak_memory_bytes": result.peak_memory_bytes,
            "finish_reason": result.finish_reason,
        },
    }
