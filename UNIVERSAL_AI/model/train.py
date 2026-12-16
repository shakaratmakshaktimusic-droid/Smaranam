"""Train Universal AI V1 from random initial weights on local JSONL text."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import random

import torch

from model import ByteTokenizer, ModelConfig, UniversalLanguageModel


def load_tokens(path: Path, tokenizer: ByteTokenizer) -> torch.Tensor:
    chunks: list[int] = []
    with path.open("r", encoding="utf-8") as source:
        for line_number, line in enumerate(source, 1):
            if not line.strip():
                continue
            record = json.loads(line)
            text = record.get("text")
            if not isinstance(text, str) or not text.strip():
                raise ValueError(f"{path}:{line_number}: expected non-empty text field")
            chunks.extend(tokenizer.encode(text, add_bos=True, add_eos=True))
    if len(chunks) < 16:
        raise ValueError("Training corpus is too small; provide at least 16 tokens")
    return torch.tensor(chunks, dtype=torch.long)


def sample_batch(tokens: torch.Tensor, batch_size: int, context: int, device: torch.device):
    if tokens.numel() <= context + 1:
        raise ValueError("Corpus must contain more tokens than context_length + 1")
    starts = torch.randint(0, tokens.numel() - context - 1, (batch_size,))
    x = torch.stack([tokens[i:i + context] for i in starts])
    y = torch.stack([tokens[i + 1:i + context + 1] for i in starts])
    return x.to(device), y.to(device)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--steps", type=int, default=1000)
    parser.add_argument("--batch-size", type=int, default=16)
    parser.add_argument("--context", type=int, default=128)
    parser.add_argument("--width", type=int, default=128)
    parser.add_argument("--layers", type=int, default=4)
    parser.add_argument("--heads", type=int, default=4)
    parser.add_argument("--learning-rate", type=float, default=3e-4)
    parser.add_argument("--seed", type=int, default=20261216)
    args = parser.parse_args()

    if args.steps < 1 or args.batch_size < 1:
        parser.error("--steps and --batch-size must be positive")
    random.seed(args.seed)
    torch.manual_seed(args.seed)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    tokenizer = ByteTokenizer()
    tokens = load_tokens(args.data, tokenizer)
    config = ModelConfig(context_length=args.context, width=args.width, layers=args.layers, heads=args.heads)
    model = UniversalLanguageModel(config).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.learning_rate, weight_decay=0.1)

    model.train()
    for step in range(1, args.steps + 1):
        x, y = sample_batch(tokens, args.batch_size, config.context_length, device)
        _, loss = model(x, y)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()
        if step == 1 or step % 50 == 0 or step == args.steps:
            print(f"step={step}/{args.steps} loss={loss.item():.4f} device={device}")

    args.output.parent.mkdir(parents=True, exist_ok=True)
    torch.save({
        "format": "universal-ai-v1",
        "config": config.to_dict(),
        "model_state": model.cpu().state_dict(),
        "training": {
            "steps": args.steps,
            "seed": args.seed,
            "final_batch_loss": float(loss.item()),
            "corpus": str(args.data),
            "initialisation": "random",
            "pretrained_weights": False,
        },
    }, args.output)
    print(f"saved={args.output} parameters={sum(p.numel() for p in model.parameters())}")


if __name__ == "__main__":
    main()
