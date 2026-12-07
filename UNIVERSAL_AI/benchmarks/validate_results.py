#!/usr/bin/env python3
"""Validate Universal AI benchmark JSON without third-party dependencies.

This validates required structure and evidence hygiene. It does not replace full
JSON Schema validation; CI can run it on Python's standard library alone.
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

HEX64 = re.compile(r"^[a-fA-F0-9]{64}$")
METRICS = (
    "cold_start_ms", "warm_start_ms", "time_to_first_token_ms",
    "time_to_first_useful_output_ms", "end_to_end_ms", "tokens_per_second",
    "inter_token_latency_ms", "idle_incremental_ram_mb", "peak_pss_mb",
    "peak_rss_mb", "artifact_size_mb", "cache_size_mb", "energy_joules",
    "temperature_delta_c", "ui_jank_frames", "foreground_stall_ms",
)
NONNEGATIVE = set(METRICS) - {"temperature_delta_c"}

def fail(message: str) -> None:
    raise ValueError(message)

def validate(data: dict) -> list[str]:
    errors: list[str] = []
    def require(condition: bool, message: str) -> None:
        if not condition:
            errors.append(message)

    for key in ("schema_version", "run_id", "timestamp_utc", "evidence_level",
                "task", "model", "runtime", "device", "workload",
                "measurements", "quality", "privacy", "notes"):
        require(key in data, f"missing top-level field: {key}")
    if errors:
        return errors

    require(data["schema_version"] == "1.0.0", "unsupported schema_version")
    require(data["evidence_level"] in {
        "synthetic_example", "host_measured", "android_emulator",
        "physical_android_measured", "published_external"
    }, "invalid evidence_level")

    model = data["model"]
    require(bool(model.get("name")), "model.name is required")
    digest = model.get("artifact_sha256")
    require(digest is None or bool(HEX64.fullmatch(digest)), "artifact_sha256 must be null or 64 hex characters")

    device = data["device"]
    require(bool(device.get("class")), "device.class is required")
    if data["evidence_level"] == "physical_android_measured":
        require(bool(device.get("model")) and bool(device.get("soc")), "physical device model and SoC are required")
        require(device.get("ram_total_mb") is not None, "physical device total RAM is required")

    workload = data["workload"]
    require(isinstance(workload.get("measured_runs"), int) and workload["measured_runs"] >= 1,
            "measured_runs must be >= 1")
    measurements = data["measurements"]
    for key in METRICS:
        require(key in measurements, f"missing measurement: {key}")
        value = measurements.get(key)
        if value is not None:
            require(isinstance(value, (int, float)) and not isinstance(value, bool),
                    f"{key} must be numeric or null")
            if key in NONNEGATIVE:
                require(value >= 0, f"{key} cannot be negative")
    if any(measurements.get(k) is None for k in METRICS):
        require(bool(data.get("measurement_notes", "").strip()),
                "measurement_notes must explain unavailable/null metrics")

    privacy = data["privacy"]
    require(privacy.get("user_content_uploaded") is False,
            "benchmark must not upload user content")
    if privacy.get("offline") is True:
        require(not privacy.get("network_requests"), "offline run cannot list network requests")

    if data["evidence_level"] == "synthetic_example":
        require("synthetic" in data.get("notes", "").lower(),
                "synthetic examples must be explicitly labelled in notes")
    if data["evidence_level"] == "physical_android_measured":
        require(device.get("class") not in ("host", "emulator"),
                "physical Android evidence cannot use host/emulator device class")
    return errors

def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python validate_results.py <result.json> [...]", file=sys.stderr)
        return 2
    failed = False
    for filename in sys.argv[1:]:
        try:
            data = json.loads(Path(filename).read_text(encoding="utf-8"))
            errors = validate(data)
            if errors:
                failed = True
                print(f"FAIL {filename}")
                for error in errors:
                    print(f"  - {error}")
            else:
                print(f"PASS {filename}")
        except Exception as exc:
            failed = True
            print(f"FAIL {filename}: {exc}")
    return 1 if failed else 0

if __name__ == "__main__":
    raise SystemExit(main())
