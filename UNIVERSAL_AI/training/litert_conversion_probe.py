"""Optional conversion experiment for project-owned models using LiteRT Torch.

Run only in the isolated conversion workflow; litert-torch is not a runtime
dependency of the Android app or the regular training environment.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import torch
import litert_torch
from training.models import ByteGRULanguageModel, ByteConvLanguageModel

def convert_one(name: str, model: torch.nn.Module, sample: torch.Tensor, output: Path) -> dict:
    model.eval()
    with torch.inference_mode():
        reference = model(sample).detach().cpu()
    edge_model = litert_torch.convert(model, (sample,))
    converted = torch.as_tensor(edge_model(sample)).detach().cpu()
    max_abs_error = float((reference - converted).abs().max().item())
    if not torch.allclose(reference, converted, atol=1e-4, rtol=1e-4):
        raise RuntimeError(f"{name}: converted output mismatch; max_abs_error={max_abs_error}")
    output.parent.mkdir(parents=True, exist_ok=True)
    edge_model.export(str(output))
    return {
        "model": name,
        "parameter_count": sum(p.numel() for p in model.parameters()),
        "output_max_abs_error": max_abs_error,
        "output_shape": list(converted.shape),
        "artifact_path": str(output),
        "artifact_bytes": output.stat().st_size,
        "parity": "passed",
    }

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="artifacts/litert")
    args = parser.parse_args()
    torch.manual_seed(20261212)
    sample = torch.randint(0, 256, (1, 32), dtype=torch.long)
    output = Path(args.output_dir)
    results = [
        convert_one("ByteGRULanguageModel",
                    ByteGRULanguageModel(context_length=32, embedding_dim=16, hidden_dim=64),
                    sample, output / "byte_gru_lm.tflite"),
        convert_one("ByteConvLanguageModel",
                    ByteConvLanguageModel(context_length=32, embedding_dim=16, channels=32),
                    sample, output / "byte_conv_lm.tflite"),
    ]
    print(json.dumps({
        "litert_torch_version": getattr(litert_torch, "__version__", "unknown"),
        "torch_version": torch.__version__,
        "results": results,
        "note": "Conversion/parity only; Android execution, quantization, latency, RAM and energy remain unverified.",
    }, indent=2))

if __name__ == "__main__":
    main()
