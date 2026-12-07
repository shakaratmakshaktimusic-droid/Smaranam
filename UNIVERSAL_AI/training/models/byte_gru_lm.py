"""Compact recurrent byte language model, trained from random initialisation.

This is the first sequence-model candidate beyond the fixed-context MLP baseline.
It is an experimental research model, not an architecture selection.
"""
from __future__ import annotations

import torch
from torch import nn


class ByteGRULanguageModel(nn.Module):
    """Predict the next byte from a fixed byte context using recurrent state."""

    def __init__(self, context_length: int = 32, embedding_dim: int = 16,
                 hidden_dim: int = 64):
        super().__init__()
        if min(context_length, embedding_dim, hidden_dim) < 1:
            raise ValueError("model dimensions must be positive")
        self.context_length = context_length
        self.embedding = nn.Embedding(256, embedding_dim)
        self.recurrent = nn.GRU(
            input_size=embedding_dim,
            hidden_size=hidden_dim,
            num_layers=1,
            batch_first=True,
        )
        self.output = nn.Linear(hidden_dim, 256)

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        if token_ids.ndim != 2 or token_ids.shape[1] != self.context_length:
            raise ValueError(
                f"expected [batch, {self.context_length}] byte IDs; got {tuple(token_ids.shape)}"
            )
        embedded = self.embedding(token_ids)
        _, hidden = self.recurrent(embedded)
        return self.output(hidden[-1])

    @torch.inference_mode()
    def generate(self, prompt: torch.Tensor, max_new_bytes: int = 64,
                 temperature: float = 0.0) -> torch.Tensor:
        """Greedy (temperature=0) or sampled autoregressive byte generation."""
        if prompt.ndim != 2 or prompt.shape[0] != 1:
            raise ValueError("generation expects a single prompt with shape [1, length]")
        if prompt.shape[1] < 1:
            raise ValueError("prompt must contain at least one byte")
        if max_new_bytes < 0 or temperature < 0:
            raise ValueError("max_new_bytes and temperature must be non-negative")
        self.eval()
        generated = prompt.to(next(self.parameters()).device)
        for _ in range(max_new_bytes):
            context = generated[:, -self.context_length:]
            if context.shape[1] < self.context_length:
                padding = torch.zeros(
                    (1, self.context_length - context.shape[1]),
                    dtype=context.dtype, device=context.device,
                )
                context = torch.cat((padding, context), dim=1)
            logits = self(context)
            if temperature == 0:
                next_byte = logits.argmax(dim=-1, keepdim=True)
            else:
                probabilities = torch.softmax(logits / temperature, dim=-1)
                next_byte = torch.multinomial(probabilities, num_samples=1)
            generated = torch.cat((generated, next_byte), dim=1)
        return generated
