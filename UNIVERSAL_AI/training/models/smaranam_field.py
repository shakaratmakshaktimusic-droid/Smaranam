"""Smaranam Adaptive Associative Field (SAAF), an original project architecture.

Tensor equations are project-defined; no GRU, Transformer, CNN or MLP block is
used. This is an experimental architecture proposal, not a claim of globally
unique scientific novelty or general intelligence.
"""
from __future__ import annotations
from dataclasses import dataclass
import math
import torch
from torch import nn
import torch.nn.functional as F

@dataclass
class AssociativeFieldState:
    predictive: torch.Tensor
    memory: torch.Tensor
    normalized_address_keys: torch.Tensor

class SmaranamAdaptiveAssociativeField(nn.Module):
    """Predictive state field with a bank of addressable associative cells."""
    def __init__(self, context_length: int = 32, width: int = 32,
                 memory_slots: int = 8, use_associative_memory: bool = True,
                 use_novelty_gate: bool = True):
        super().__init__()
        if min(context_length, width, memory_slots) < 1:
            raise ValueError("context_length, width and memory_slots must be positive")
        self.context_length = context_length
        self.width = width
        self.memory_slots = memory_slots
        self.use_associative_memory = use_associative_memory
        self.use_novelty_gate = use_novelty_gate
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

    def initial_state(self, batch_size: int, device: torch.device | None = None) -> AssociativeFieldState:
        if batch_size < 1:
            raise ValueError("batch_size must be positive")
        target_device = device if device is not None else self.byte_codes.device
        predictive = torch.zeros((batch_size, self.width), device=target_device, dtype=self.byte_codes.dtype)
        memory = torch.zeros((batch_size, self.memory_slots, self.width),
                             device=target_device, dtype=self.byte_codes.dtype)
        return AssociativeFieldState(predictive=predictive, memory=memory,\n                                    normalized_address_keys=F.normalize(self.address_keys, dim=-1))

    def step(self, byte_ids: torch.Tensor, carry: AssociativeFieldState) -> tuple[torch.Tensor, AssociativeFieldState]:
        if byte_ids.ndim != 1:
            raise ValueError("step expects byte_ids with shape [batch]")
        if byte_ids.dtype != torch.long:
            raise TypeError("byte IDs must use torch.long dtype")
        if carry.predictive.shape != (byte_ids.shape[0], self.width):
            raise ValueError("predictive state shape does not match batch and model width")
        if carry.memory.shape != (byte_ids.shape[0], self.memory_slots, self.width):
            raise ValueError("associative memory shape does not match batch and model dimensions")
        if carry.normalized_address_keys.shape != (self.memory_slots, self.width):
            raise ValueError("normalized address-key state does not match model dimensions")
        event = F.embedding(byte_ids, self.byte_codes)
        previous, memory = carry.predictive, carry.memory
        if self.use_associative_memory:
            address_query = previous + event
            address_scores = torch.matmul(address_query, carry.normalized_address_keys.transpose(0, 1)) / math.sqrt(self.width)
            address_weights = torch.softmax(address_scores, dim=-1)
            recalled = torch.sum(memory * address_weights.unsqueeze(-1), dim=1)
            novelty = torch.linalg.vector_norm(event - recalled, dim=-1, keepdim=True)
            write_gate = (torch.sigmoid(self.novelty_gain * novelty + self.novelty_bias)
                          if self.use_novelty_gate else torch.ones_like(novelty))
            candidate = torch.tanh(event + torch.matmul(previous, self.state_field)
                                   + torch.matmul(recalled, self.read_field))
            write_weights = address_weights.unsqueeze(-1) * write_gate.unsqueeze(-1)
            write_rate = torch.sigmoid(self.write_rate_logit)
            memory = memory * (1.0 - write_rate * write_weights) + (
                write_rate * write_weights * candidate.unsqueeze(1))
        else:
            recalled = torch.zeros_like(previous)
            candidate = torch.tanh(event + torch.matmul(previous, self.state_field))
        retention = torch.sigmoid(self.retention_logit)
        predictive = torch.tanh(
            retention * previous + event + torch.matmul(recalled, self.read_field)
            + torch.matmul(candidate, self.write_field)
        )
        logits = torch.matmul(predictive, self.output_field)
        return logits, AssociativeFieldState(predictive=predictive, memory=memory,\n                                            normalized_address_keys=carry.normalized_address_keys)

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        if token_ids.ndim != 2 or token_ids.shape[1] != self.context_length:
            raise ValueError(f"expected [batch, {self.context_length}] byte IDs")
        if token_ids.dtype != torch.long:
            raise TypeError("byte IDs must use torch.long dtype")
        carry = self.initial_state(token_ids.shape[0], token_ids.device)
        logits = None
        for position in range(self.context_length):
            logits, carry = self.step(token_ids[:, position], carry)
        assert logits is not None
        return logits

    @torch.inference_mode()
    def generate(self, prompt: torch.Tensor, max_new_bytes: int = 32) -> torch.Tensor:
        if prompt.ndim != 2 or prompt.shape[0] != 1 or prompt.shape[1] < 1:
            raise ValueError("generation expects a non-empty prompt with shape [1, length]")
        if prompt.dtype != torch.long:
            raise TypeError("prompt must use torch.long byte IDs")
        if not isinstance(max_new_bytes, int) or max_new_bytes < 0:
            raise ValueError("max_new_bytes must be a non-negative integer")
        self.eval()
        prompt = prompt.to(self.byte_codes.device)
        carry = self.initial_state(1, self.byte_codes.device)
        logits = None
        for position in range(prompt.shape[1]):
            logits, carry = self.step(prompt[:, position], carry)
        assert logits is not None
        generated = prompt
        for _ in range(max_new_bytes):
            next_byte = logits.argmax(dim=-1)
            generated = torch.cat((generated, next_byte[:, None]), dim=1)
            logits, carry = self.step(next_byte, carry)
        return generated

    def parameter_report(self) -> dict[str, int]:
        count = sum(parameter.numel() for parameter in self.parameters())
        return {"parameter_count": count, "parameter_bytes_fp32": count * 4,
                "memory_slots": self.memory_slots, "width": self.width,
                "context_length": self.context_length}
