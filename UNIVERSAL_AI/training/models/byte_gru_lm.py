"""Compact recurrent byte language model, trained from random initialisation."""
from __future__ import annotations
import math
import torch
from torch import nn

class ByteGRULanguageModel(nn.Module):
    """Predict the next byte from a fixed byte context using recurrent state."""
    def __init__(self, context_length: int = 32, embedding_dim: int = 16, hidden_dim: int = 64):
        super().__init__()
        if min(context_length, embedding_dim, hidden_dim) < 1:
            raise ValueError("model dimensions must be positive")
        self.context_length = context_length
        self.embedding = nn.Embedding(256, embedding_dim)
        self.recurrent = nn.GRU(input_size=embedding_dim, hidden_size=hidden_dim,
                                num_layers=1, batch_first=True)
        self.output = nn.Linear(hidden_dim, 256)

    @staticmethod
    def _validate_byte_ids(token_ids: torch.Tensor) -> None:
        if token_ids.dtype != torch.long:
            raise TypeError("byte token IDs must use torch.long dtype")
        if token_ids.numel() and (bool((token_ids < 0).any()) or bool((token_ids > 255).any())):
            raise ValueError("byte token IDs must be in the inclusive range 0..255")

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        if token_ids.ndim != 2 or token_ids.shape[1] != self.context_length:
            raise ValueError(f"expected [batch, {self.context_length}] byte IDs; got {tuple(token_ids.shape)}")
        if token_ids.dtype != torch.long:
            raise TypeError("byte token IDs must use torch.long dtype")
        # Embedding performs the index bounds check on the active device. Avoid
        # tensor reductions and scalar synchronisation on every inference call.
        embedded = self.embedding(token_ids)
        _, hidden = self.recurrent(embedded)
        return self.output(hidden[-1])

    @torch.inference_mode()
    def generate(self, prompt: torch.Tensor, max_new_bytes: int = 64,
                 temperature: float = 0.0) -> torch.Tensor:
        """Greedy or sampled generation; short prompts are left-padded with byte 0.

        Padding is provisional: byte zero is also valid input data. A dedicated
        BOS token is required before this convention is production-ready.
        """
        if prompt.ndim != 2 or prompt.shape[0] != 1 or prompt.shape[1] < 1:
            raise ValueError("generation expects a non-empty prompt with shape [1, length]")
        self._validate_byte_ids(prompt)
        if not isinstance(max_new_bytes, int) or max_new_bytes < 0:
            raise ValueError("max_new_bytes must be a non-negative integer")
        if not isinstance(temperature, (int, float)) or not math.isfinite(temperature) or temperature < 0:
            raise ValueError("temperature must be a finite non-negative number")
        self.eval()
        generated = prompt.to(next(self.parameters()).device)
        for _ in range(max_new_bytes):
            context = generated[:, -self.context_length:]
            if context.shape[1] < self.context_length:
                padding = torch.zeros((1, self.context_length - context.shape[1]),
                                      dtype=context.dtype, device=context.device)
                context = torch.cat((padding, context), dim=1)
            logits = self(context)
            if temperature == 0:
                next_byte = logits.argmax(dim=-1, keepdim=True)
            else:
                probabilities = torch.softmax(logits / temperature, dim=-1)
                next_byte = torch.multinomial(probabilities, num_samples=1)
            generated = torch.cat((generated, next_byte), dim=1)
        return generated
