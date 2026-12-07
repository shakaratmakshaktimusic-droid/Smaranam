"""Byte-level data utilities for from-scratch model experiments.

This module deliberately downloads nothing. Callers provide the corpus bytes
and are responsible for recording provenance and licence information.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass

import torch


@dataclass(frozen=True)
class CorpusSplits:
    train: torch.Tensor
    validation: torch.Tensor
    sha256: str
    byte_count: int


def split_byte_corpus(raw: bytes, validation_fraction: float = 0.1, context_length: int = 16) -> CorpusSplits:
    if not raw:
        raise ValueError("Corpus must not be empty")
    if not 0.0 < validation_fraction < 0.5:
        raise ValueError("validation_fraction must be between 0 and 0.5")
    split_at = int(len(raw) * (1.0 - validation_fraction))
    if split_at <= context_length or len(raw) - split_at < 2:
        raise ValueError("Corpus is too small for the requested split and context length")
    train = torch.tensor(list(raw[:split_at]), dtype=torch.long)
    validation = torch.tensor(list(raw[split_at - context_length :]), dtype=torch.long)
    return CorpusSplits(train, validation, hashlib.sha256(raw).hexdigest(), len(raw))


def sample_next_byte_batch(data: torch.Tensor, batch_size: int, context_length: int,
                           generator: torch.Generator, device: torch.device) -> tuple[torch.Tensor, torch.Tensor]:
    if data.numel() <= context_length:
        raise ValueError("Data segment must be longer than context_length")
    starts = torch.randint(0, data.numel() - context_length, (batch_size,), generator=generator)
    offsets = torch.arange(context_length)
    x = data[starts[:, None] + offsets[None, :]]
    y = data[starts + context_length]
    return x.to(device), y.to(device)
