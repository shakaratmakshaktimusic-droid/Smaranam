"""Matched-parameter tiny sequence-mechanism comparison from random initialisation.

Compares a compact recurrent state update with local-window content attention.
Synthetic tasks isolate short-range XOR and long-range running parity. This is
a mechanism probe, not a proposed final architecture or language model.
"""
from __future__ import annotations

import argparse
import json
import statistics
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import torch
from torch import nn
from torch.nn import functional as F


@dataclass(frozen=True)
class Settings:
    train_length: int = 24
    eval_lengths: tuple[int, ...] = (24, 64)
    batch_size: int = 32
    steps: int = 180
    eval_examples: int = 512
    learning_rate: float = 0.01
    seeds: tuple[int, ...] = (11, 23, 37)
    attention_window: int = 8


def make_targets(bits: torch.Tensor, task: str) -> torch.Tensor:
    if task == "local_xor":
        previous = torch.zeros_like(bits)
        previous[:, 1:] = bits[:, :-1]
        return torch.bitwise_xor(bits, previous)
    if task == "running_parity":
        return torch.remainder(torch.cumsum(bits, dim=1), 2)
    if task.startswith("delayed_copy_"):
        delay = int(task.rsplit("_", 1)[1])
        if delay < 1:
            raise ValueError("delay must be positive")
        targets = torch.zeros_like(bits)
        if delay < bits.shape[1]:
            targets[:, delay:] = bits[:, :-delay]
        return targets
    raise ValueError(f"unknown task: {task}")


def make_batch(batch_size: int, length: int, task: str,
               generator: torch.Generator) -> tuple[torch.Tensor, torch.Tensor]:
    bits = torch.randint(0, 2, (batch_size, length), generator=generator)
    return bits, make_targets(bits, task)


class RecurrentStateModel(nn.Module):
    """One learned state vector updated once per input symbol."""
    def __init__(self, hidden: int = 11):
        super().__init__()
        self.input_weight = nn.Parameter(torch.empty(1, hidden))
        self.state_weight = nn.Parameter(torch.empty(hidden, hidden))
        self.state_bias = nn.Parameter(torch.zeros(hidden))
        self.initial_state = nn.Parameter(torch.zeros(hidden))
        self.output = nn.Linear(hidden, 2)
        nn.init.xavier_uniform_(self.input_weight)
        nn.init.orthogonal_(self.state_weight)

    def forward(self, bits: torch.Tensor) -> torch.Tensor:
        batch, length = bits.shape
        state = self.initial_state.unsqueeze(0).expand(batch, -1)
        outputs = []
        for position in range(length):
            current = bits[:, position].float().unsqueeze(-1)
            state = torch.tanh(current @ self.input_weight + state @ self.state_weight + self.state_bias)
            outputs.append(self.output(state))
        return torch.stack(outputs, dim=1)


class GatedRecurrentStateModel(nn.Module):
    """Parameter-matched gated state update with an explicit retention path.

    The gate interpolates between the previous state and a new tanh candidate.
    This isolates whether learned state retention helps beyond a plain tanh RNN.
    """
    def __init__(self, hidden: int = 8):
        super().__init__()
        self.candidate_input = nn.Parameter(torch.empty(1, hidden))
        self.candidate_state = nn.Parameter(torch.empty(hidden, hidden))
        self.candidate_bias = nn.Parameter(torch.zeros(hidden))
        self.gate_input = nn.Parameter(torch.empty(1, hidden))
        self.gate_state = nn.Parameter(torch.empty(hidden, hidden))
        self.gate_bias = nn.Parameter(torch.zeros(hidden))
        self.output = nn.Linear(hidden, 2)
        nn.init.xavier_uniform_(self.candidate_input)
        nn.init.orthogonal_(self.candidate_state)
        nn.init.xavier_uniform_(self.gate_input)
        nn.init.orthogonal_(self.gate_state)

    def forward(self, bits: torch.Tensor) -> torch.Tensor:
        batch, length = bits.shape
        state = bits.new_zeros((batch, 8), dtype=torch.float32)
        outputs = []
        for position in range(length):
            current = bits[:, position].float().unsqueeze(-1)
            candidate = torch.tanh(
                current @ self.candidate_input
                + state @ self.candidate_state
                + self.candidate_bias
            )
            gate = torch.sigmoid(
                current @ self.gate_input
                + state @ self.gate_state
                + self.gate_bias
            )
            state = gate * candidate + (1.0 - gate) * state
            outputs.append(self.output(state))
        return torch.stack(outputs, dim=1)


class LocalWindowAttentionModel(nn.Module):
    """Single-head causal content attention restricted to a fixed recent window."""
    def __init__(self, width: int = 6, window: int = 8):
        super().__init__()
        self.window = window
        self.embedding = nn.Embedding(2, width)
        self.query = nn.Linear(width, width, bias=False)
        self.key = nn.Linear(width, width, bias=False)
        self.value = nn.Linear(width, width, bias=False)
        self.context = nn.Linear(width, width, bias=False)
        self.relative_bias = nn.Parameter(torch.zeros(window))
        self.output = nn.Linear(width, 2)
        positions = torch.arange(512)
        distance = positions[:, None] - positions[None, :]
        allowed = (distance >= 0) & (distance < window)
        self.register_buffer("allowed_mask", allowed, persistent=False)
        self.register_buffer("distance_index", distance.clamp(0, window - 1), persistent=False)

    def forward_dense_reference(self, bits: torch.Tensor) -> torch.Tensor:
        """Dense masked implementation retained as a numerical reference."""
        length = bits.shape[1]
        embedded = self.embedding(bits)
        q, k, v = self.query(embedded), self.key(embedded), self.value(embedded)
        scores = (q @ k.transpose(-2, -1)) / (q.shape[-1] ** 0.5)
        distance = self.distance_index[:length, :length]
        mask = self.allowed_mask[:length, :length]
        scores = scores + self.relative_bias[distance]
        scores = scores.masked_fill(~mask.unsqueeze(0), -1.0e9)
        weights = torch.softmax(scores, dim=-1)
        hidden = torch.tanh(self.context(weights @ v))
        return self.output(hidden)

    def forward_local_window(self, bits: torch.Tensor) -> torch.Tensor:
        """Vectorised O(length × window) causal attention using indexed windows."""
        length = bits.shape[1]
        embedded = self.embedding(bits)
        q, k, v = self.query(embedded), self.key(embedded), self.value(embedded)
        positions = torch.arange(length, device=bits.device)
        offsets = torch.arange(self.window - 1, -1, -1, device=bits.device)
        key_positions = positions[:, None] - offsets[None, :]
        valid = key_positions >= 0
        gather_indices = key_positions.clamp_min(0)
        local_keys = k[:, gather_indices, :]
        local_values = v[:, gather_indices, :]
        scores = (q.unsqueeze(2) * local_keys).sum(dim=-1) / (q.shape[-1] ** 0.5)
        scores = scores + self.relative_bias[offsets].view(1, 1, self.window)
        scores = scores.masked_fill(~valid.unsqueeze(0), -1.0e9)
        weights = torch.softmax(scores, dim=-1)
        context = (weights.unsqueeze(-1) * local_values).sum(dim=2)
        hidden = torch.tanh(self.context(context))
        return self.output(hidden)

    def forward(self, bits: torch.Tensor) -> torch.Tensor:
        return self.forward_local_window(bits)


def parameter_count(model: nn.Module) -> int:
    return sum(parameter.numel() for parameter in model.parameters())


def estimate_forward_macs(mechanism: str, length: int, attention_window: int = 8) -> int:
    """Analytical multiply-accumulate estimate for one inference sequence.

    Counts matrix/vector multiply-accumulates only; excludes nonlinearities,
    softmax, elementwise operations, indexing, memory traffic and runtime overhead.
    """
    if mechanism == "recurrent_state":
        return 154 * length
    if mechanism == "gated_recurrent_state":
        return 160 * length
    if mechanism == "local_window_attention":
        # The vectorised kernel computes a fixed-width gathered window at each position;
        # masked prefix slots are still included in the arithmetic estimate.
        return 156 * length + 12 * length * attention_window
    raise ValueError(f"unknown mechanism: {mechanism}")


def build_model(mechanism: str, settings: Settings) -> nn.Module:
    if mechanism == "recurrent_state":
        return RecurrentStateModel(hidden=11)
    if mechanism == "gated_recurrent_state":
        return GatedRecurrentStateModel(hidden=8)
    if mechanism == "local_window_attention":
        return LocalWindowAttentionModel(width=6, window=settings.attention_window)
    raise ValueError(f"unknown mechanism: {mechanism}")


def evaluate(model: nn.Module, task: str, length: int, examples: int, seed: int) -> dict:
    generator = torch.Generator().manual_seed(seed)
    bits, targets = make_batch(examples, length, task, generator)
    model.eval()
    with torch.no_grad():
        logits = model(bits)
        loss = F.cross_entropy(logits.reshape(-1, 2), targets.reshape(-1)).item()
        correct = (logits.argmax(-1) == targets)
        accuracy = correct.float().mean().item()
        active_start = int(task.rsplit("_", 1)[1]) if task.startswith("delayed_copy_") else 0
        active_logits = logits[:, active_start:, :]
        active_targets = targets[:, active_start:]
        active_loss = F.cross_entropy(active_logits.reshape(-1, 2), active_targets.reshape(-1)).item()
        active_accuracy = (active_logits.argmax(-1) == active_targets).float().mean().item()
    return {"length": length, "loss": loss, "accuracy": accuracy,
            "active_loss": active_loss, "active_accuracy": active_accuracy}


def run_one(mechanism: str, task: str, seed: int, settings: Settings) -> dict:
    torch.manual_seed(seed)
    model = build_model(mechanism, settings)
    params = parameter_count(model)
    if params != 178:
        raise AssertionError(f"parameter matching changed: {mechanism} has {params}")
    optimizer = torch.optim.Adam(model.parameters(), lr=settings.learning_rate)
    generator = torch.Generator().manual_seed(seed + 10000)
    started = time.perf_counter()
    model.train()
    initial_loss = None
    for step in range(settings.steps):
        bits, targets = make_batch(settings.batch_size, settings.train_length, task, generator)
        logits = model(bits)
        loss = F.cross_entropy(logits.reshape(-1, 2), targets.reshape(-1))
        if initial_loss is None:
            initial_loss = loss.item()
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        optimizer.step()
    training_seconds = time.perf_counter() - started
    evaluations = [evaluate(model, task, length, settings.eval_examples, seed + 30000 + length)
                   for length in settings.eval_lengths]
    return {
        "mechanism": mechanism, "task": task, "seed": seed,
        "parameter_count": params, "training_steps": settings.steps,
        "training_tokens_seen": settings.steps * settings.batch_size * settings.train_length,
        "initial_training_loss": initial_loss, "final_training_loss": loss.item(),
        "training_seconds": training_seconds, "evaluations": evaluations,
    }


def compare_attention_kernel_latency(length: int = 64, batch_size: int = 32,
                                   repeats: int = 25, seed: int = 701) -> dict:
    """Same-process forward latency comparison using identical weights and inputs."""
    if length < 1 or batch_size < 1 or repeats < 3:
        raise ValueError("length and batch_size must be positive; repeats must be at least 3")
    torch.manual_seed(seed)
    model = LocalWindowAttentionModel(width=6, window=8).eval()
    generator = torch.Generator().manual_seed(seed + 1)
    bits = torch.randint(0, 2, (batch_size, length), generator=generator)
    with torch.no_grad():
        for _ in range(5):
            model.forward_dense_reference(bits)
            model.forward_local_window(bits)
        dense_times, local_times = [], []
        for _ in range(repeats):
            started = time.perf_counter()
            model.forward_dense_reference(bits)
            dense_times.append(time.perf_counter() - started)
            started = time.perf_counter()
            model.forward_local_window(bits)
            local_times.append(time.perf_counter() - started)
    def summary(values: list[float]) -> dict:
        ordered = sorted(values)
        return {"median_seconds": statistics.median(ordered),
                "p95_seconds": ordered[min(len(ordered) - 1, int(0.95 * len(ordered)))]}
    return {"length": length, "batch_size": batch_size, "repeats": repeats,
            "dense_reference": summary(dense_times), "local_window": summary(local_times)}


def benchmark(settings: Settings = Settings()) -> dict:
    rows = []
    for task in ("local_xor", "running_parity", "delayed_copy_4", "delayed_copy_12"):
        for mechanism in ("recurrent_state", "gated_recurrent_state", "local_window_attention"):
            trials = [run_one(mechanism, task, seed, settings) for seed in settings.seeds]
            eval_summary = []
            for length in settings.eval_lengths:
                vals = [next(item for item in trial["evaluations"] if item["length"] == length)
                        for trial in trials]
                eval_summary.append({
                    "length": length,
                    "median_loss": statistics.median(v["loss"] for v in vals),
                    "median_accuracy": statistics.median(v["accuracy"] for v in vals),
                    "median_active_accuracy": statistics.median(v["active_accuracy"] for v in vals),
                    "estimated_forward_macs_per_sequence": estimate_forward_macs(
                        mechanism, length, settings.attention_window
                    ),
                    "parameter_bytes_fp32": 178 * 4,
                })
            rows.append({
                "task": task, "mechanism": mechanism, "parameter_count": trials[0]["parameter_count"],
                "seed_count": len(trials), "training_steps": settings.steps,
                "training_tokens_seen_per_seed": trials[0]["training_tokens_seen"],
                "median_training_seconds": statistics.median(t["training_seconds"] for t in trials),
                "median_final_training_loss": statistics.median(t["final_training_loss"] for t in trials),
                "evaluation": eval_summary, "trials": trials,
            })
    return {
        "experiment": "matched_parameter_recurrent_state_vs_local_window_attention",
        "evidence_level": "host_measured_synthetic",
        "environment": {"torch": str(torch.__version__), "device": "cpu"},
        "settings": asdict(settings), "results": rows,
        "attention_kernel_latency": compare_attention_kernel_latency(),
        "limitations": [
            "Two deliberately small synthetic tasks; not natural language or general intelligence.",
            "Exactly matched trainable parameter count (178), data exposure, steps and optimiser; runtime operations differ by design.",
            "Local attention has a fixed finite window; recurrent state has sequential dependencies.",
            "The recurrent model is a minimal tanh state update, not a broad state-space model family.",
            "No physical memory, energy, thermal, Android or user-perceived latency measurement.",
            "Only three seeds; repeat with more seeds and task generators before conclusions.",
        ],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    parser.add_argument("--steps", type=int, default=600)
    args = parser.parse_args()
    result = benchmark(Settings(steps=args.steps))
    rendered = json.dumps(result, indent=2)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered + "\n", encoding="utf-8")
        print(f"Wrote sequence-mechanism results to {args.output}")
    else:
        print(rendered)


if __name__ == "__main__":
    main()
