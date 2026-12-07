"""Byte-level data utilities. No network access or implicit corpus downloads."""
from __future__ import annotations
import hashlib
from dataclasses import dataclass
from typing import Sequence
import torch

@dataclass(frozen=True)
class CorpusSplits:
    train: torch.Tensor
    validation: torch.Tensor
    sha256: str
    byte_count: int

def _encode(raw: bytes) -> torch.Tensor:
    return torch.tensor(list(raw), dtype=torch.long)

def split_byte_corpus(raw: bytes, validation_fraction: float = 0.1, context_length: int = 16) -> CorpusSplits:
    if not raw:
        raise ValueError("Corpus must not be empty")
    if not 0.0 < validation_fraction < 0.5:
        raise ValueError("validation_fraction must be between 0 and 0.5")
    split_at = int(len(raw) * (1.0 - validation_fraction))
    if split_at <= context_length or len(raw) - split_at < 2:
        raise ValueError("Corpus is too small for the requested split and context length")
    train = _encode(raw[:split_at])
    validation = _encode(raw[split_at - context_length:])
    return CorpusSplits(train, validation, hashlib.sha256(raw).hexdigest(), len(raw))

def split_document_corpus(train_documents: Sequence[bytes], validation_documents: Sequence[bytes]) -> CorpusSplits:
    """Build splits from disjoint whole documents; never divide a document."""
    if not train_documents or not validation_documents:
        raise ValueError("At least one training and one validation document are required")
    if any(not item for item in (*train_documents, *validation_documents)):
        raise ValueError("Documents must not be empty")
    train_raw = b"\n".join(train_documents)
    validation_raw = b"\n".join(validation_documents)
    fingerprint = hashlib.sha256()
    fingerprint.update(b"document-separated-v1\0")
    for label, docs in ((b"train", train_documents), (b"validation", validation_documents)):
        fingerprint.update(label + b"\0")
        for document in docs:
            fingerprint.update(len(document).to_bytes(8, "big"))
            fingerprint.update(document)
    return CorpusSplits(_encode(train_raw), _encode(validation_raw),
                        fingerprint.hexdigest(), len(train_raw) + len(validation_raw))

def sample_next_byte_batch(data: torch.Tensor, batch_size: int, context_length: int,
                           generator: torch.Generator, device: torch.device) -> tuple[torch.Tensor, torch.Tensor]:
    if batch_size < 1 or context_length < 1:
        raise ValueError("batch_size and context_length must be positive")
    if data.numel() <= context_length:
        raise ValueError("Data segment must be longer than context_length")
    starts = torch.randint(0, data.numel() - context_length, (batch_size,), generator=generator)
    offsets = torch.arange(context_length)
    x = data[starts[:, None] + offsets[None, :]]
    y = data[starts + context_length]
    return x.to(device), y.to(device)
