"""Algorithmic key-value recall task for SAAF's associative memory."""
from __future__ import annotations
import json, time
from typing import Any, Callable
import torch
import torch.nn.functional as F
from .models import ByteContextMLP, SmaranamAdaptiveAssociativeField

def make_batch(batch_size: int, pairs: int, generator: torch.Generator) -> tuple[torch.Tensor, torch.Tensor]:
    key_order = torch.argsort(torch.rand((batch_size, pairs), generator=generator), dim=1)
    values = torch.randint(0, 16, (batch_size, pairs), generator=generator)
    query_index = torch.randint(0, pairs, (batch_size, 1), generator=generator)
    query_key = key_order.gather(1, query_index)
    target = 128 + values.gather(1, query_index).squeeze(1)
    interleaved = torch.stack((key_order, 128 + values), dim=-1).flatten(1)
    return torch.cat((interleaved, query_key), dim=1).long(), target.long()

def evaluate(model: torch.nn.Module, pairs: int, episodes: int, seed: int) -> dict[str, float]:
    generator = torch.Generator(device="cpu").manual_seed(seed)
    model.eval()
    total_loss = 0.0
    correct = 0
    seen = 0
    with torch.inference_mode():
        for _ in range((episodes + 127) // 128):
            x, y = make_batch(128, pairs, generator)
            logits = model(x)
            total_loss += float(F.cross_entropy(logits, y, reduction="sum").item())
            correct += int((logits.argmax(-1) == y).sum().item())
            seen += y.numel()
    return {"cross_entropy": total_loss / seen, "accuracy": correct / seen, "episodes": seen}

def _train(factory: Callable[[], torch.nn.Module], steps: int, pairs: int,
           seed: int, learning_rate: float) -> dict[str, Any]:
    torch.manual_seed(seed)
    model = factory()
    optimizer = torch.optim.AdamW(model.parameters(), lr=learning_rate, weight_decay=0.0)
    generator = torch.Generator(device="cpu").manual_seed(seed + 1)
    model.train()
    start = time.perf_counter()
    for _ in range(steps):
        x, y = make_batch(64, pairs, generator)
        optimizer.zero_grad(set_to_none=True)
        loss = F.cross_entropy(model(x), y)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()
    elapsed = time.perf_counter() - start
    metrics = evaluate(model, pairs, 2048, seed + 2)
    return {"parameter_count": sum(p.numel() for p in model.parameters()), "learning_rate": learning_rate,
            "training_seconds": elapsed, "final_training_loss": float(loss.item()),
            "validation": metrics, "model": model.__class__.__name__}

def run(steps: int = 600, pairs: int = 4, seed: int = 211) -> dict[str, Any]:
    if steps < 1 or pairs < 2 or pairs > 8:
        raise ValueError("steps must be positive and pairs must be between 2 and 8")
    context = pairs * 2 + 1
    candidates = [
        ("SAAF_full_memory", lambda: SmaranamAdaptiveAssociativeField(
            context_length=context, width=32, memory_slots=16, use_associative_memory=True), 0.005),
        ("SAAF_without_memory", lambda: SmaranamAdaptiveAssociativeField(
            context_length=context, width=32, memory_slots=16, use_associative_memory=False), 0.005),
        ("SAAF_without_read_gate", lambda: SmaranamAdaptiveAssociativeField(
            context_length=context, width=32, memory_slots=16, use_read_gate=False), 0.005),
        ("MLP_reference_control", lambda: ByteContextMLP(
            context_length=context, embedding_dim=8, hidden_dim=64), 0.003),
    ]
    results = []
    for name, factory, learning_rate in candidates:
        metrics = _train(factory, steps, pairs, seed, learning_rate)
        results.append({"candidate": name, **metrics})
    return {
        "experiment": "random_episode_key_value_associative_recall",
        "status": "algorithmic_memory_diagnostic_not_language_understanding",
        "protocol": {"steps": steps, "pairs_per_episode": pairs, "batch_size": 64,
                     "context_length": context, "seed": seed, "random_mapping_each_episode": True},
        "results": results,
        "interpretation_rule": "SAAF memory is useful only if full-memory accuracy improves over its no-memory ablation on held-out random mappings.",
    }

def main() -> None:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=600)
    parser.add_argument("--pairs", type=int, default=4)
    parser.add_argument("--seed", type=int, default=211)
    args = parser.parse_args()
    print(json.dumps(run(args.steps, args.pairs, args.seed), indent=2))

if __name__ == "__main__":
    main()
