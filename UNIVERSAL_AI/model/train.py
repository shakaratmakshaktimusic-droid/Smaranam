"""Train Universal AI V1 from random initial weights on local JSONL text.

Documents are split before window sampling so validation text never leaks into
training windows. Each JSONL record must contain a non-empty "text" field.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import random

import torch

from model import ByteTokenizer, ModelConfig, UniversalLanguageModel


def load_documents(path: Path, tokenizer: ByteTokenizer, context: int) -> list[torch.Tensor]:
    documents: list[torch.Tensor] = []
    with path.open("r", encoding="utf-8") as source:
        for line_number, line in enumerate(source, 1):
            if not line.strip():
                continue
            record = json.loads(line)
            text = record.get("text")
            if not isinstance(text, str) or not text.strip():
                raise ValueError(f"{path}:{line_number}: expected non-empty text field")
            tokens = tokenizer.encode(text, add_bos=True, add_eos=True)
            if len(tokens) > context + 1:
                documents.append(torch.tensor(tokens, dtype=torch.long))
    if len(documents) < 2:
        raise ValueError(
            f"Need at least two documents longer than context_length + 1 ({context + 1} tokens)"
        )
    return documents


def split_documents(
    documents: list[torch.Tensor], validation_fraction: float, seed: int
) -> tuple[list[torch.Tensor], list[torch.Tensor]]:
    if not 0.0 < validation_fraction < 1.0:
        raise ValueError("validation_fraction must be between 0 and 1")
    if len(documents) < 2:
        raise ValueError("At least two documents are required for a document-level split")
    indices = list(range(len(documents)))
    random.Random(seed).shuffle(indices)
    validation_count = max(1, min(len(indices) - 1, round(len(indices) * validation_fraction)))
    validation_indices = set(indices[:validation_count])
    train = [doc for index, doc in enumerate(documents) if index not in validation_indices]
    validation = [doc for index, doc in enumerate(documents) if index in validation_indices]
    return train, validation


def sample_batch(
    documents: list[torch.Tensor],
    batch_size: int,
    context: int,
    device: torch.device,
    generator: torch.Generator | None = None,
):
    if not documents or batch_size < 1:
        raise ValueError("documents and batch_size must be non-empty/positive")
    selected = torch.randint(len(documents), (batch_size,), generator=generator)
    xs, ys = [], []
    for index in selected.tolist():
        tokens = documents[index]
        if tokens.numel() <= context:
            raise ValueError("Every document must contain more than context tokens")
        start = int(torch.randint(tokens.numel() - context, (1,), generator=generator).item())
        xs.append(tokens[start:start + context])
        ys.append(tokens[start + 1:start + context + 1])
    return torch.stack(xs).to(device), torch.stack(ys).to(device)


@torch.no_grad()
def estimate_loss(
    model: UniversalLanguageModel,
    documents: list[torch.Tensor],
    batch_size: int,
    context: int,
    device: torch.device,
    batches: int,
    seed: int,
) -> float:
    model.eval()
    generator = torch.Generator().manual_seed(seed)
    losses = []
    for _ in range(batches):
        x, y = sample_batch(documents, batch_size, context, device, generator)
        _, loss = model(x, y)
        losses.append(float(loss.item()))
    model.train()
    return sum(losses) / len(losses)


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
    parser.add_argument("--validation-fraction", type=float, default=0.2)
    parser.add_argument("--eval-batches", type=int, default=8)
    parser.add_argument("--eval-interval", type=int, default=100)
    parser.add_argument("--seed", type=int, default=20261216)
    args = parser.parse_args()

    if args.steps < 1 or args.batch_size < 1 or args.eval_batches < 1 or args.eval_interval < 1:
        parser.error("--steps, --batch-size, --eval-batches and --eval-interval must be positive")
    if args.learning_rate <= 0:
        parser.error("--learning-rate must be positive")
    random.seed(args.seed)
    torch.manual_seed(args.seed)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    tokenizer = ByteTokenizer()
    documents = load_documents(args.data, tokenizer, args.context)
    train_docs, validation_docs = split_documents(
        documents, args.validation_fraction, args.seed
    )
    config = ModelConfig(
        context_length=args.context, width=args.width, layers=args.layers, heads=args.heads
    )
    model = UniversalLanguageModel(config).to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=args.learning_rate, weight_decay=0.1)

    last_loss = None
    for step in range(1, args.steps + 1):
        model.train()
        x, y = sample_batch(train_docs, args.batch_size, config.context_length, device)
        _, loss = model(x, y)
        optimizer.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        optimizer.step()
        last_loss = float(loss.item())
        if step == 1 or step % args.eval_interval == 0 or step == args.steps:
            train_loss = estimate_loss(
                model, train_docs, args.batch_size, config.context_length,
                device, args.eval_batches, args.seed + step
            )
            validation_loss = estimate_loss(
                model, validation_docs, args.batch_size, config.context_length,
                device, args.eval_batches, args.seed + 100000 + step
            )
            print(
                f"step={step}/{args.steps} train_loss={train_loss:.4f} "
                f"validation_loss={validation_loss:.4f} device={device}"
            )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    torch.save({
        "format": "universal-ai-v1",
        "config": config.to_dict(),
        "model_state": model.cpu().state_dict(),
        "training": {
            "steps": args.steps,
            "seed": args.seed,
            "final_batch_loss": last_loss,
            "final_train_loss": train_loss,
            "final_validation_loss": validation_loss,
            "train_document_count": len(train_docs),
            "validation_document_count": len(validation_docs),
            "validation_fraction": args.validation_fraction,
            "corpus": str(args.data),
            "initialisation": "random",
            "pretrained_weights": False,
        },
    }, args.output)
    print(f"saved={args.output} parameters={sum(p.numel() for p in model.parameters())}")


if ___name__ == "__main__":
    main()
