import tempfile
import unittest
from pathlib import Path

import torch

from model import ByteTokenizer, ModelConfig, UniversalLanguageModel
from train import estimate_loss, load_documents, sample_batch, split_documents


class TrainingDataTests(unittest.TestCase):
    def setUp(self):
        tokenizer = ByteTokenizer()
        self.documents = [
            torch.tensor(tokenizer.encode(("document-%d " % i) + ("text " * 30), add_eos=True))
            for i in range(10)
        ]

    def test_document_split_is_deterministic_and_disjoint(self):
        train_a, validation_a = split_documents(self.documents, 0.2, 42)
        train_b, validation_b = split_documents(self.documents, 0.2, 42)
        self.assertEqual([x.tolist() for x in train_a], [x.tolist() for x in train_b])
        self.assertEqual([x.tolist() for x in validation_a], [x.tolist() for x in validation_b])
        self.assertEqual(len(train_a), 8)
        self.assertEqual(len(validation_a), 2)
        self.assertTrue(set(map(id, train_a)).isdisjoint(set(map(id, validation_a))))

    def test_split_rejects_invalid_fraction(self):
        with self.assertRaises(ValueError):
            split_documents(self.documents, 0.0, 1)

    def test_batch_windows_have_expected_shapes_and_shift(self):
        x, y = sample_batch(self.documents, 3, 12, torch.device("cpu"))
        self.assertEqual(tuple(x.shape), (3, 12))
        self.assertEqual(tuple(y.shape), (3, 12))
        torch.testing.assert_close(x[:, 1:], y[:, :-1])

    def test_jsonl_loader_filters_too_short_documents(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "corpus.jsonl"
            path.write_text(
                '{"text":"short"}\n'
                '{"text":"' + ("long enough " * 20) + '"}\n'
                '{"text":"' + ("another long document " * 10) + '"}\n',
                encoding="utf-8",
            )
            docs = load_documents(path, ByteTokenizer(), context=16)
            self.assertEqual(len(docs), 2)

    def test_loader_requires_two_usable_documents(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "corpus.jsonl"
            path.write_text('{"text":"' + ("one long document " * 5) + '"}\n', encoding="utf-8")
            with self.assertRaises(ValueError):
                load_documents(path, ByteTokenizer(), context=8)

    def test_validation_loss_is_finite_and_does_not_train(self):
        config = ModelConfig(context_length=12, width=16, layers=1, heads=2)
        model = UniversalLanguageModel(config)
        before = [p.detach().clone() for p in model.parameters()]
        loss = estimate_loss(model, self.documents, 2, 12, torch.device("cpu"), 2, 9)
        self.assertTrue(torch.isfinite(torch.tensor(loss)).item())
        for old, new in zip(before, model.parameters()):
            torch.testing.assert_close(old, new)


if __name__ == "__main__":
    unittest.main()
