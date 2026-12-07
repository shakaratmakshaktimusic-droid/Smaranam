"""Small from-scratch byte next-token baseline.

This fixed-context MLP is an engineering and learning baseline only. It is not
selected as the project's final architecture or claimed to be a capable LLM.
All parameters are initialised locally by PyTorch modules / explicit random init.
"""
from __future__ import annotations

import torch
from torch import nn
from torch.nn import functional as F


class ByteContextMLP(nn.Module):
    """Predict the next byte from a fixed window of preceding byte IDs."""

    def __init__(self, context_length: int = 16, embedding_dim: int = 8,
                 hidden_dim: int = 64):
        super().__init__()
        if context_length < 1 or embedding_dim < 1 or hidden_dim < 1:
            raise ValueError("model dimensions must be positive")
        self.context_length = context_length
        self.embedding = nn.Embedding(256, embedding_dim)
        self.position_embedding = nn.Parameter(torch.empty(context_length, embedding_dim))
        self.hidden = nn.Linear(context_length * embedding_dim, hidden_dim)
        self.output = nn.Linear(hidden_dim, 256)
        nn.init.normal_(self.position_embedding, mean=0.0, std=0.02)

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        if token_ids.ndim != 2 or token_ids.shape[1] != self.context_length:
            raise ValueError(
                f"expected [batch, {self.context_length}] byte IDs; got {tuple(token_ids.shape)}"
            )
        embedded = self.embedding(token_ids) + self.position_embedding.unsqueeze(0)
        flattened = embedded.reshape(token_ids.shape[0], -1)
        return self.output(F.gelu(self.hidden(flattened)))
