import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path

import torch
from torch import nn

from training.checkpoint import load_checkpoint
from training.data import split_byte_corpus
from training.engine import TrainingConfig, train_model


class PipelineFixtureModel(nn.Module):
    """Test-only toy predictor; NOT a proposed project architecture."""
    def __init__(self):
        super().__init__()
        self.embedding = nn.Embedding(256, 24)
        self.output = nn.Linear(24, 256)

    def forward(self, token_ids):
        return self.output(self.embedding(token_ids[:, -1]))


class VersionedFixtureModel(PipelineFixtureModel):
    def __init__(self, architecture_version):
        super().__init__()
        self.architecture_version = architecture_version


class TrainingEngineTests(unittest.TestCase):
    def test_training_reduces_held_out_loss_and_saves_reloadable_checkpoint(self):
        torch.manual_seed(5)
        corpus = (b"abcabcabcabcabcabcabcabcabcabcabcabc" * 80)
        splits = split_byte_corpus(corpus, validation_fraction=0.2, context_length=8)
        model = PipelineFixtureModel()
        config = TrainingConfig(steps=180, batch_size=32, context_length=8,
                                learning_rate=0.025, evaluation_batches=12, seed=11)
        with tempfile.TemporaryDirectory() as directory:
            checkpoint = Path(directory) / "smoke.pt"
            metrics = train_model(model, splits, config, checkpoint)
            self.assertTrue(checkpoint.is_file())
            self.assertLess(metrics["final_validation_loss"], metrics["initial_validation_loss"])
            restored = PipelineFixtureModel()
            optimizer = torch.optim.AdamW(restored.parameters(), lr=config.learning_rate)
            info = load_checkpoint(checkpoint, model=restored, optimizer=optimizer)
            self.assertEqual(info["step"], config.steps)
            self.assertEqual(metrics["parameter_count"], sum(p.numel() for p in restored.parameters()))

    def test_before_and_after_losses_reuse_identical_validation_windows(self):
        torch.manual_seed(13)
        corpus = (b'fixed validation windows make fair comparisons ' * 80)
        splits = split_byte_corpus(corpus, validation_fraction=0.2, context_length=8)
        model = PipelineFixtureModel()
        config = TrainingConfig(steps=3, batch_size=8, context_length=8,
                                learning_rate=0.01, evaluation_batches=3, seed=29)
        import training.engine as engine
        real_loss = engine._loss
        sampler_states = []

        def capture_state(model_arg, data, config_arg, generator, device):
            sampler_states.append(generator.get_state().clone())
            return real_loss(model_arg, data, config_arg, generator, device)

        with tempfile.TemporaryDirectory() as directory:
            with patch('training.engine._loss', side_effect=capture_state):
                train_model(model, splits, config, Path(directory) / 'fixed.pt')
        self.assertEqual(len(sampler_states), 2)
        self.assertTrue(torch.equal(sampler_states[0], sampler_states[1]))

    def test_resume_continues_from_saved_step(self):
        torch.manual_seed(9)
        corpus = (b"xyzxyzxyzxyzxyzxyzxyzxyzxyzxyz" * 80)
        splits = split_byte_corpus(corpus, validation_fraction=0.2, context_length=8)
        model = PipelineFixtureModel()
        with tempfile.TemporaryDirectory() as directory:
            checkpoint = Path(directory) / "resume.pt"
            first = TrainingConfig(steps=20, batch_size=16, context_length=8,
                                   learning_rate=0.02, evaluation_batches=4, seed=23)
            train_model(model, splits, first, checkpoint)
            second = TrainingConfig(steps=35, batch_size=16, context_length=8,
                                    learning_rate=0.02, evaluation_batches=4, seed=23)
            metrics = train_model(model, splits, second, checkpoint, resume_from=checkpoint)
            self.assertEqual(metrics["resumed_from_step"], 20)
            self.assertEqual(metrics["steps"], 35)

    def test_checkpoint_records_architecture_version(self):
        splits = split_byte_corpus((b"versioned model corpus " * 80), validation_fraction=0.2, context_length=8)
        config = TrainingConfig(steps=2, batch_size=8, context_length=8,
                                learning_rate=0.01, evaluation_batches=2, seed=31)
        with tempfile.TemporaryDirectory() as directory:
            checkpoint = Path(directory) / "versioned.pt"
            model = VersionedFixtureModel("SAAF-v0.2")
            train_model(model, splits, config, checkpoint)
            restored = VersionedFixtureModel("SAAF-v0.2")
            info = load_checkpoint(checkpoint, model=restored)
            self.assertEqual(info["metadata"]["architecture_version"], "SAAF-v0.2")

    def test_resume_rejects_architecture_version_mismatch_before_loading_weights(self):
        splits = split_byte_corpus((b"versioned model corpus " * 80), validation_fraction=0.2, context_length=8)
        config = TrainingConfig(steps=2, batch_size=8, context_length=8,
                                learning_rate=0.01, evaluation_batches=2, seed=37)
        with tempfile.TemporaryDirectory() as directory:
            checkpoint = Path(directory) / "versioned.pt"
            train_model(VersionedFixtureModel("SAAF-v0.1"), splits, config, checkpoint)
            with self.assertRaisesRegex(ValueError, "architecture version mismatch"):
                train_model(VersionedFixtureModel("SAAF-v0.2"), splits, config,
                            checkpoint, resume_from=checkpoint)

    def test_data_split_is_deterministic_and_records_fingerprint(self):
        raw = b"original synthetic bytes " * 20
        first = split_byte_corpus(raw, context_length=4)
        second = split_byte_corpus(raw, context_length=4)
        self.assertEqual(first.sha256, second.sha256)
        self.assertTrue(torch.equal(first.train, second.train))
        self.assertTrue(torch.equal(first.validation, second.validation))

    def test_rejects_too_small_corpus(self):
        with self.assertRaises(ValueError):
            split_byte_corpus(b"tiny", context_length=8)


if __name__ == "__main__":
    unittest.main()
