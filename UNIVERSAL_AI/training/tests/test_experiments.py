import unittest

from training.experiments import validate_experiment


VALID = {
    "experiment_id": "tiny-byte-smoke",
    "hypothesis": "A tiny randomly initialised predictor can reduce held-out next-byte loss on a deterministic toy corpus.",
    "entrypoint": "training.smoke_experiment.run",
    "dataset_card": "DATASET_CARD_SYNTHETIC_TOY.md",
    "seed": 17,
    "budgets": {"max_runtime_seconds": 120, "max_steps": 200, "max_ram_mb": 1024, "max_disk_mb": 128},
    "metrics": ["train_loss", "validation_loss", "parameter_count", "wall_time_seconds"],
    "acceptance": ["Held-out loss decreases on the fixed synthetic validation split."],
    "network_access": False,
    "requires_human_approval": True,
}


class ExperimentSpecTests(unittest.TestCase):
    def test_valid_spec(self):
        self.assertEqual(validate_experiment(VALID), [])

    def test_rejects_arbitrary_entrypoint(self):
        spec = dict(VALID, entrypoint="os.system")
        self.assertTrue(any("allowlist" in e for e in validate_experiment(spec)))

    def test_rejects_unbounded_or_excessive_budget(self):
        spec = dict(VALID, budgets={**VALID["budgets"], "max_runtime_seconds": 999999})
        self.assertTrue(any("max_runtime_seconds" in e for e in validate_experiment(spec)))

    def test_rejects_network_access_and_no_approval(self):
        spec = dict(VALID, network_access=True, requires_human_approval=False)
        errors = validate_experiment(spec)
        self.assertTrue(any("network_access" in e for e in errors))
        self.assertTrue(any("human_approval" in e for e in errors))

    def test_rejects_unknown_fields(self):
        spec = dict(VALID, shell_command="curl example.com")
        self.assertTrue(any("Unknown fields" in e for e in validate_experiment(spec)))


if __name__ == "__main__":
    unittest.main()
