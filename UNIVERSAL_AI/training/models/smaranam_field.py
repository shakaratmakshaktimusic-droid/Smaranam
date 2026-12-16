"""Smaranam Adaptive Associative Field (SAAF) v0.3.

Project-defined predictive state with dynamic key/value associative memory and
a learned retrieval gate. Experimental, not a claim of globally unique
mathematics or general intelligence.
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
    memory_keys: torch.Tensor
    memory_values: torch.Tensor
    occupancy: torch.Tensor
    pending_event: torch.Tensor
    pending_valid: torch.Tensor
    normalized_address_keys: torch.Tensor

class SmaranamAdaptiveAssociativeField(nn.Module):
    architecture_version = "SAAF-v0.3"

    def __init__(self, context_length: int = 32, width: int = 32,
                 memory_slots: int = 8, use_associative_memory: bool = True,
                 use_novelty_gate: bool = True, use_read_gate: bool = True):
        super().__init__()
        if min(context_length, width, memory_slots) < 1:
            raise ValueError("context_length, width and memory_slots must be positive")
        self.context_length = context_length
        self.width = width
        self.memory_slots = memory_slots
        self.use_associative_memory = use_associative_memory
        self.use_novelty_gate = use_novelty_gate
        self.use_read_gate = use_read_gate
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
        self.read_gain = nn.Parameter(torch.tensor(1.0))
        self.read_bias = nn.Parameter(torch.tensor(-4.0))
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
        dtype = self.byte_codes.dtype
        predictive = torch.zeros((batch_size, self.width), device=target_device, dtype=dtype)
        memory_keys = torch.zeros((batch_size, self.memory_slots, self.width), device=target_device, dtype=dtype)
        memory_values = torch.zeros_like(memory_keys)
        occupancy = torch.zeros((batch_size, self.memory_slots, 1), device=target_device, dtype=dtype)
        pending_event = torch.zeros((batch_size, self.width), device=target_device, dtype=dtype)
        pending_valid = torch.zeros((batch_size, 1), device=target_device, dtype=dtype)
        normalized_keys = F.normalize(self.address_keys, dim=-1)
        return AssociativeFieldState(predictive, memory_keys, memory_values, occupancy,
                                     pending_event, pending_valid, normalized_keys)

    def _validate_byte_ids(self, byte_ids: torch.Tensor) -> None:
        if byte_ids.device != self.byte_codes.device:
            raise ValueError("byte IDs and model parameters must be on the same device")
        # Python bool() over a tensor is data-dependent and breaks torch.export tracing.
        # Exported embedding ops still enforce index bounds at execution time.
        if not torch.compiler.is_compiling() and byte_ids.numel():
            if bool((byte_ids < 0).any()) or bool((byte_ids > 255).any()):
                raise ValueError("byte IDs must be in the inclusive range 0..255")

    def step(self, byte_ids: torch.Tensor, carry: AssociativeFieldState,
             compute_logits: bool = True, validate_byte_ids: bool = True) -> tuple[torch.Tensor | None, AssociativeFieldState]:
        if byte_ids.ndim != 1:
            raise ValueError("step expects byte_ids with shape [batch]")
        if byte_ids.dtype != torch.long:
            raise TypeError("byte IDs must use torch.long dtype")
        batch = byte_ids.shape[0]
        if batch < 1:
            raise ValueError("step requires a non-empty batch")
        if validate_byte_ids:
            self._validate_byte_ids(byte_ids)
        expected_memory = (batch, self.memory_slots, self.width)
        if carry.predictive.shape != (batch, self.width):
            raise ValueError("predictive state shape does not match batch and model width")
        if carry.memory_keys.shape != expected_memory or carry.memory_values.shape != expected_memory:
            raise ValueError("associative key/value memory shape does not match model dimensions")
        if carry.occupancy.shape != (batch, self.memory_slots, 1):
            raise ValueError("memory occupancy shape does not match model dimensions")
        if carry.pending_event.shape != (batch, self.width) or carry.pending_valid.shape != (batch, 1):
            raise ValueError("pending-event state shape does not match model dimensions")
        if carry.normalized_address_keys.shape != (self.memory_slots, self.width):
            raise ValueError("normalized address-key state does not match model dimensions")

        event = F.embedding(byte_ids, self.byte_codes)
        previous = carry.predictive
        memory_keys, memory_values, occupancy = carry.memory_keys, carry.memory_values, carry.occupancy
        recalled = torch.zeros_like(previous)

        if self.use_associative_memory:
            query_key = F.normalize(event, dim=-1).unsqueeze(1)
            stored_keys = F.normalize(memory_keys, dim=-1)
            read_scores = torch.matmul(query_key, stored_keys.transpose(1, 2)).squeeze(1) * 8.0
            read_scores = read_scores + torch.log(occupancy.squeeze(-1) + 1e-6)
            read_weights = torch.softmax(read_scores, dim=-1)
            read_confidence = read_scores.max(dim=-1, keepdim=True).values
            read_gate = (torch.sigmoid(self.read_gain * read_confidence + self.read_bias)
                         if self.use_read_gate else torch.ones_like(read_confidence))
            recalled = torch.sum(memory_values * read_weights.unsqueeze(-1), dim=1) * read_gate

            write_query = F.normalize(carry.pending_event, dim=-1)
            write_scores = torch.matmul(write_query,
                                         carry.normalized_address_keys.transpose(0, 1)) * 4.0
            write_weights = torch.softmax(write_scores, dim=-1).unsqueeze(-1)
            prior_match = torch.sum(memory_keys * write_weights, dim=1)
            novelty = (carry.pending_event - prior_match).square().mean(dim=-1, keepdim=True)
            write_gate = (torch.sigmoid(self.novelty_gain * novelty + self.novelty_bias)
                          if self.use_novelty_gate else torch.ones_like(novelty))
            write_strength = (torch.sigmoid(self.write_rate_logit) * write_weights
                              * write_gate.unsqueeze(-1) * carry.pending_valid.unsqueeze(-1))
            memory_keys = memory_keys + write_strength * (carry.pending_event.unsqueeze(1) - memory_keys)
            memory_values = memory_values + write_strength * (event.unsqueeze(1) - memory_values)
            occupancy = occupancy + write_strength * (1.0 - occupancy)

        read_contribution = torch.matmul(recalled, self.read_field)
        candidate = torch.tanh(event + torch.matmul(previous, self.state_field) + read_contribution)
        predictive = torch.tanh(
            torch.sigmoid(self.retention_logit) * previous + event
            + read_contribution + torch.matmul(candidate, self.write_field)
        )
        logits = torch.matmul(predictive + recalled, self.output_field) if compute_logits else None
        next_state = AssociativeFieldState(
            predictive, memory_keys, memory_values, occupancy, event,
            torch.ones_like(carry.pending_valid), carry.normalized_address_keys)
        return logits, next_state

    def forward(self, token_ids: torch.Tensor) -> torch.Tensor:
        if token_ids.ndim != 2 or token_ids.shape[1] != self.context_length:
            raise ValueError(f"expected [batch, {self.context_length}] byte IDs")
        if token_ids.dtype != torch.long:
            raise TypeError("byte IDs must use torch.long dtype")
        self._validate_byte_ids(token_ids)
        carry = self.initial_state(token_ids.shape[0], token_ids.device)
        logits = None
        for position in range(self.context_length):
            logits, carry = self.step(token_ids[:, position], carry,
                                      compute_logits=(position == self.context_length - 1),
                                      validate_byte_ids=False)
        assert logits is not None
        return logits

    @torch.inference_mode()
    def generate(self, prompt: torch.Tensor, max_new_bytes: int = 32) -> torch.Tensor:
        if prompt.ndim != 2 or prompt.shape[0] != 1 or prompt.shape[1] < 1:
            raise ValueError("generation expects a non-empty prompt with shape [1, length]")
        if prompt.dtype != torch.long:
            raise TypeError("prompt must use torch.long byte IDs")
        self._validate_byte_ids(prompt)
        if not isinstance(max_new_bytes, int) or max_new_bytes < 0:
            raise ValueError("max_new_bytes must be a non-negative integer")
        self.eval()
        prompt = prompt.to(self.byte_codes.device)
        carry = self.initial_state(1, self.byte_codes.device)
        logits = None
        for position in range(prompt.shape[1]):
            logits, carry = self.step(prompt[:, position], carry, validate_byte_ids=False)
        assert logits is not None
        generated = prompt
        for _ in range(max_new_bytes):
            next_byte = logits.argmax(dim=-1)
            generated = torch.cat((generated, next_byte[:, None]), dim=1)
            logits, carry = self.step(next_byte, carry, validate_byte_ids=False)
        return generated

    def parameter_report(self) -> dict[str, int | str]:
        count = sum(parameter.numel() for parameter in self.parameters())
        return {"architecture_version": self.architecture_version,
                "parameter_count": count, "parameter_bytes_fp32": count * 4,
                "memory_slots": self.memory_slots, "width": self.width,
                "context_length": self.context_length}
