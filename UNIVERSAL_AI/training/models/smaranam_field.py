"""Smaranam Adaptive Associative Field (SAAF), an original project architecture.

This implementation uses only tensor operations and project-defined state and
memory equations. It is not a wrapper around an RNN, Transformer, CNN or MLP.
It is an experimental architecture proposal, not a claim of globally unique
scientific novelty or general intelligence.
"""
from __future__ import annotations
import math
import torch
from torch import nn
import torch.nn.functional as F

class SmaranamAdaptiveAssociativeField(nn.Module):
    """A predictive state field with per-sequence sparse associative memory.

    Each byte event changes a continuous state and a small bank of addressable
    memory cells. A learned address field chooses where to read/write; a
    novelty gate controls write strength. Memory is local to each input window
    and resets at each forward call.
    """
    def __init__(self, context_length: int = 32, width: int = 48,
                 memory_slots: int = 8):
        super().__init__()
        if min(context_length, width, memory_slots) < 1:
            raise ValueError("context_length, width and memory_slots must be positive")
        self.context_length = context_length
        self.width = width
        self.memory_slots = memory_slots
        self.byte_codes = nn.Parameter(torch.empty(256, width))
        self.address_keys = nn.Parameter(torch.empty(memory_slots, width))
        self.state_field = nn.Parameter(torch.empty(width, width))
        self.read_field = nn.Parameter(torch.empty(width, width))
        self.write_field = nn.Parameter(torch.empty(width, width))
        self.output_field = nn.Parameter(torch.empty(width, 256))
        self.retention_logit = nn.Parameter(torch.tensor(0.0))
        self.write_rate_logit = nn.Parameter(torch.tensor(-1.5))
        self.novelty_gain = nn.Parameter(torch.tensor(1.0))
        self.novelty_bias = nn.Parameter(torch.tensor(0.0))
        self.reset_parameters()

    def reset_parameters(self) -> None:
        for parameter in (self.byte_codes, self.address_keys):
            nn.init.normal_(parameter, mean=0.0, std=1.0 / math.sqrt(self.width))
        for parameter in (self.state_field, self.read_field, self.write_field):
            nn.init.orthogonal_(parameter)
            with torch.no_grad():
                parameter.mul_(0.5)
        nn.init.xavier_uniform_(self.output_field)

    def _validate(self, token_ids: torch.Tensor) -> None:
        if token_ids.ndim != 2 or token_ids.shape[1] != self.context_length:
            raise ValueError(f"expected [batch, {self.context_length}] byte IDs")
        if token_ids.dtype != torch.long:
            raise TypeError("byte IDs must use torch.long dtype")

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        self._validate(token_ids)
        batch = token_ids.shape[0]
        device, dtype = token_ids.device, self.byte_codes.dtype
        state = torch.zeros((batch, self.width), device=device, dtype=dtype)
        memory = torch.zeros((batch, self.memory_slots, self.width), device=device, dtype=dtype)
        keys = F.normalize(self.address_keys, dim=-1)
        retention = torch.sigmoid(self.retention_logit)
        write_rate = torch.sigmoid(self.write_rate_logit)
        scale = math.sqrt(self.width)
        for position in range(self.context_length):
            event = F.embedding(token_ids[:, position], self.byte_codes)
            address_query = state + event
            address_scores = torch.matmul(address_query, keys.transpose(0, 1)) / scale
            address_weights = torch.softmax(address_scores, dim=-1)
            recalled = torch.sum(memory * address_weights.unsqueeze(-1), dim=1)
            prediction_residual = event - recalled
            novelty = torch.linalg.vector_norm(prediction_residual, dim=-1, keepdim=True)
            write_gate = torch.sigmoid(self.novelty_gain * novelty + self.novelty_bias)
            candidate = torch.tanh(
                event
                + torch.matmul(state, self.state_field)
                + torch.matmul(recalled, self.read_field)
            )
            write_weights = address_weights.unsqueeze(-1) * write_gate.unsqueeze(-1)
            memory = memory * (1.0 - write_rate * write_weights) + write_rate * write_weights * candidate.unsqueeze(1)
            state = torch.tanh(
                retention * state
                + event
                + torch.matmul(recalled, self.read_field)
                + torch.matmul(candidate, self.write_field)
            )
        return torch.matmul(state, self.output_field)

    def parameter_report(self) -> dict[str, int]:
        count = sum(parameter.numel() for parameter in self.parameters())
        return {"parameter_count": count, "parameter_bytes_fp32": count * 4,
                "memory_slots": self.memory_slots, "width": self.width,
                "context_length": self.context_length}
