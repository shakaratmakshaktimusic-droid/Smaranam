import copy
import unittest
from validate_results import validate

BASE = {
    "schema_version": "1.0.0", "run_id": "test-001",
    "timestamp_utc": "2026-12-07T00:00:00Z",
    "evidence_level": "host_measured",
    "task": {"id": "smoke", "category": "chat", "dataset": "internal-smoke", "split": "test"},
    "model": {"name": "fixture", "revision": "local", "artifact_sha256": None,
              "parameter_count": None, "weight_format": "n/a", "quantization": "n/a"},
    "runtime": {"name": "python-fixture", "version": "3", "backend": "cpu"},
    "device": {"class": "host", "manufacturer": "test", "model": "CI",
               "soc": "unknown", "ram_total_mb": None, "android_version": None},
    "workload": {"warmup_runs": 0, "measured_runs": 1, "concurrency": 1, "cold_or_warm": "warm"},
    "measurements": {
        "cold_start_ms": None, "warm_start_ms": None, "time_to_first_token_ms": None,
        "time_to_first_useful_output_ms": None, "end_to_end_ms": None,
        "tokens_per_second": None, "inter_token_latency_ms": None,
        "idle_incremental_ram_mb": None, "peak_pss_mb": None, "peak_rss_mb": None,
        "artifact_size_mb": None, "cache_size_mb": None, "energy_joules": None,
        "temperature_delta_c": None, "ui_jank_frames": None, "foreground_stall_ms": None
    },
    "quality": {"metric_name": "not-measured", "score": None, "scale": None,
                "human_reviewed": False},
    "privacy": {"offline": True, "user_content_uploaded": False,
                "telemetry_enabled": False, "network_requests": []},
    "measurement_notes": "Fixture contains no performance measurements.",
    "notes": "Synthetic test fixture; not a device benchmark."
}

class BenchmarkValidatorTests(unittest.TestCase):
    def test_valid_fixture(self):
        self.assertEqual(validate(copy.deepcopy(BASE)), [])

    def test_rejects_negative_latency(self):
        item = copy.deepcopy(BASE)
        item["measurements"]["end_to_end_ms"] = -1
        self.assertTrue(any("cannot be negative" in e for e in validate(item)))

    def test_rejects_uploaded_user_content(self):
        item = copy.deepcopy(BASE)
        item["privacy"]["user_content_uploaded"] = True
        self.assertTrue(any("must not upload" in e for e in validate(item)))

    def test_requires_notes_for_null_metrics(self):
        item = copy.deepcopy(BASE)
        item["measurement_notes"] = ""
        self.assertTrue(any("measurement_notes" in e for e in validate(item)))

    def test_physical_evidence_requires_device_identity(self):
        item = copy.deepcopy(BASE)
        item["evidence_level"] = "physical_android_measured"
        self.assertTrue(any("physical device total RAM" in e for e in validate(item)))

if __name__ == "__main__":
    unittest.main()
