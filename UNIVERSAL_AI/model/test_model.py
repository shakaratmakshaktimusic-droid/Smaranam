import unittest

import torch

from model import ByteTokenizer, ModelConfig, UniversalLanguageModel


class TokenizerTests(unittest.TestCase):
    def test_round_trip_unicode(self):
        tokenizer = ByteTokenizer()
        text = "Universal AI — कृष्ण"
        self.assertEqual(tokenizer.decode(tokenizer.encode(text)), text)

    def test_reserved_tokens_are_not_decoded(self):
        self.assertEqual(ByteTokenizer().decode([1, 2, 0]), "")


class ModelTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(7)
        self.config = ModelConfig(context_length=16, width=32, layers=2, heads=4, dropout=0.0)
        self.model = UniversalLanguageModel(self.config).eval()

    def test_forward_and_loss_shapes(self):
        inputs = torch.randint(0, self.config.vocab_size, (2, 8))
        logits, loss = self.model(inputs, inputs)
        self.assertEqual(tuple(logits.shape), (2, 8, self.config.vocab_size))
        self.assertTrue(torch.isfinite(loss).item())

    def test_causal_attention_hides_future_tokens(self):
        first = torch.tensor([[1, 10, 11, 12]])
        changed_future = torch.tensor([[1, 10, 99, 98]])
        with torch.no_grad():
            logits_a, _ = self.model(first)
            logits_b, _ = self.model(changed_future)
        torch.testing.assert_close(logits_a[:, :2], logits_b[:, :2])

    def test_context_limit_is_enforced(self):
        with self.assertRaises(ValueError):
            self.model(torch.ones((1, 17), dtype=torch.long))


if __name__ == "__main__":
    unittest.main()
