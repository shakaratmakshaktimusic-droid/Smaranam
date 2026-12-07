"""Compact causal-convolution byte language model, randomly initialised."""
from __future__ import annotations
import torch
from torch import nn
import torch.nn.functional as F

class ByteConvLanguageModel(nn.Module):
    """Fixed-context causal temporal convolutions for next-byte prediction."""
    def __init__(self, context_length: int = 32, embedding_dim: int = 16, channels: int = 32):
        super().__init__()
        if min(context_length, embedding_dim, channels) < 1:
            raise ValueError("model dimensions must be positive")
        self.context_length = context_length
        self.embedding = nn.Embedding(256, embedding_dim)
        self.conv1 = nn.Conv1d(embedding_dim, channels, kernel_size=5)
        self.conv2 = nn.Conv1d(channels, channels, kernel_size=3)
        self.output = nn.Linear(channels, 256)

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        if token_ids.ndim != 2 or token_ids.shape[1] != self.context_length:
            raise ValueError(f"expected [batch, {self.context_length}] byte IDs; got {tuple(token_ids.shape)}")
        if token_ids.dtype != torch.long:
            raise TypeError("byte token IDs must use torch.long dtype")
        length = token_ids.shape[1]
        x = self.embedding(token_ids).transpose(1, 2)
        x = F.pad(x, (4, 0))
        x = F.gelu(self.conv1(x))
        x = F.pad(x, (2, 0))
        x = F.gelu(self.conv2(x))
        return self.output(x[:, :, length - 1])

    @torch.inference_mode()
    def generate(self, prompt: torch.Tensor, max_new_bytes: int = 64) -> torch.Tensor:
        if prompt.ndim != 2 or prompt.shape[0] != 1 or prompt.shape[1] < 1:
            raise ValueError("generation expects a non-empty prompt with shape [1, length]")
        if prompt.dtype != torch.long or bool((prompt < 0).any()) or bool((prompt > 255).any()):
            raise ValueError("prompt must contain byte IDs in the range 0..255")
        if not isinstance(max_new_bytes, int) or max_new_bytes < 0:
            raise ValueError("max_new_bytes must be a non-negative integer")
        self.eval()
        generated = prompt.to(next(self.parameters()).device)
        for _ in range(max_new_bytes):
            context = generated[:, -self.context_length:]
            if context.shape[1] < self.context_length:
                padding = torch.zeros((1, self.context_length - context.shape[1]),
                                      dtype=context.dtype, device=context.device)
                context = torch.cat((padding, context), dim=1)
            next_byte = self(context).argmax(dim=-1, keepdim=True)
            generated = torch.cat((generated, next_byte), dim=1)
        return generated
