"""Bounded vector-only long-term memory prototype for SAAF.

This stores numerical representations only, never raw prompts or text. It is a
separate module from the per-stream transient memory inside SAAF.
"""
from __future__ import annotations
import torch
from torch import nn
import torch.nn.functional as F

class SAAFLongTermMemory(nn.Module):
    def __init__(self, capacity: int = 64, width: int = 32,
                 merge_threshold: float = 0.86, confidence_decay: float = 0.995):
        super().__init__()
        if capacity < 1 or width < 1:
            raise ValueError("capacity and width must be positive")
        if not 0.0 <= merge_threshold <= 1.0:
            raise ValueError("merge_threshold must be between 0 and 1")
        if not 0.0 < confidence_decay <= 1.0:
            raise ValueError("confidence_decay must be in (0, 1]")
        self.capacity = capacity
        self.width = width
        self.merge_threshold = merge_threshold
        self.confidence_decay = confidence_decay
        self.register_buffer("keys", torch.zeros(capacity, width))
        self.register_buffer("values", torch.zeros(capacity, width))
        self.register_buffer("confidence", torch.zeros(capacity))
        self.register_buffer("ages", torch.zeros(capacity, dtype=torch.long))
        self.register_buffer("observations", torch.zeros(capacity, dtype=torch.long))
        self.register_buffer("occupied", torch.zeros(capacity, dtype=torch.bool))

    @torch.no_grad()
    def observe(self, keys: torch.Tensor, values: torch.Tensor,
                confidence: torch.Tensor | None = None) -> dict[str, int]:
        if keys.ndim != 2 or keys.shape[1] != self.width:
            raise ValueError(f"keys must have shape [batch, {self.width}]")
        if values.shape != keys.shape:
            raise ValueError("values must have the same shape as keys")
        if confidence is None:
            confidence = torch.ones(keys.shape[0], device=keys.device, dtype=keys.dtype)
        if confidence.shape != (keys.shape[0],):
            raise ValueError("confidence must have shape [batch]")
        if not torch.isfinite(keys).all() or not torch.isfinite(values).all():
            raise ValueError("memory representations must be finite")
        if not torch.isfinite(confidence).all() or (confidence < 0).any() or (confidence > 1).any():
            raise ValueError("confidence values must be finite and in [0, 1]")
        keys = F.normalize(keys.to(self.keys.device, dtype=self.keys.dtype), dim=-1)
        values = values.to(self.values.device, dtype=self.values.dtype)
        confidence = confidence.to(self.confidence.device, dtype=self.confidence.dtype)
        self.advance_time()
        merged = inserted = replaced = 0
        for index in range(keys.shape[0]):
            key, value = keys[index], values[index]
            if self.occupied.any():
                similarity = torch.mv(self.keys, key)
                similarity = similarity.masked_fill(~self.occupied, -2.0)
                best_score, best_slot = similarity.max(dim=0)
            else:
                best_score, best_slot = torch.tensor(-2.0, device=key.device), torch.tensor(0, device=key.device)
            if float(best_score.item()) >= self.merge_threshold:
                slot = int(best_slot.item())
                count = int(self.observations[slot].item())
                rate = 1.0 / (count + 1.0)
                self.keys[slot] = F.normalize((1.0 - rate) * self.keys[slot] + rate * key, dim=0)
                self.values[slot] = (1.0 - rate) * self.values[slot] + rate * value
                self.confidence[slot] = (1.0 - rate) * self.confidence[slot] + rate * confidence[index]
                self.observations[slot] += 1
                self.ages[slot] = 0
                merged += 1
            else:
                free = torch.nonzero(~self.occupied, as_tuple=False)
                if free.numel():
                    slot = int(free[0, 0].item())
                    inserted += 1
                else:
                    utility = self.confidence * torch.pow(
                        torch.tensor(self.confidence_decay, device=self.confidence.device),
                        self.ages.to(self.confidence.dtype))
                    slot = int(torch.argmin(utility).item())
                    replaced += 1
                self.keys[slot] = key
                self.values[slot] = value
                self.confidence[slot] = confidence[index]
                self.ages[slot] = 0
                self.observations[slot] = 1
                self.occupied[slot] = True
        return {"merged": merged, "inserted": inserted, "replaced": replaced,
                "occupied": int(self.occupied.sum().item())}

    @torch.no_grad()
    def advance_time(self, steps: int = 1) -> None:
        if steps < 1:
            raise ValueError("steps must be positive")
        self.ages[self.occupied] += steps
        self.confidence[self.occupied] *= self.confidence_decay ** steps

    @torch.no_grad()
    def recall(self, query: torch.Tensor, top_k: int = 4) -> tuple[torch.Tensor, torch.Tensor]:
        if query.ndim != 2 or query.shape[1] != self.width:
            raise ValueError(f"query must have shape [batch, {self.width}]")
        if top_k < 1:
            raise ValueError("top_k must be positive")
        query = F.normalize(query.to(self.keys.device, dtype=self.keys.dtype), dim=-1)
        k = min(top_k, self.capacity)
        scores = torch.matmul(query, self.keys.transpose(0, 1))
        scores = scores * self.confidence.unsqueeze(0)
        scores = scores.masked_fill(~self.occupied.unsqueeze(0), -1.0)
        selected_scores, indices = torch.topk(scores, k=k, dim=-1)
        selected_values = self.values[indices]
        selected_values = selected_values * (selected_scores > -1.0).unsqueeze(-1)
        return selected_values, selected_scores

    @torch.no_grad()
    def clear(self) -> None:
        self.keys.zero_()
        self.values.zero_()
        self.confidence.zero_()
        self.ages.zero_()
        self.observations.zero_()
        self.occupied.zero_()
