import unittest
import torch
from training.models import SmaranamAdaptiveAssociativeField
from training.saaf_experiment import run

class SmaranamAdaptiveAssociativeFieldTests(unittest.TestCase):
    def test_forward_shape_and_finite_logits(self):
        model = SmaranamAdaptiveAssociativeField(context_length=12, width=16, memory_slots=4)
        logits = model(torch.randint(0, 256, (3, 12), dtype=torch.long))
        self.assertEqual(tuple(logits.shape), (3, 256))
        self.assertTrue(torch.isfinite(logits).all())

    def test_rejects_wrong_context_and_dtype(self):
        model = SmaranamAdaptiveAssociativeField(context_length=8)
        with self.assertRaises(ValueError):
            model(torch.ones((1, 7), dtype=torch.long))
        with self.assertRaises(TypeError):
            model(torch.ones((1, 8), dtype=torch.int32))

    def test_memory_is_local_to_each_forward_call(self):
        torch.manual_seed(8)
        model = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3).eval()
        sample = torch.randint(0, 256, (1, 8), dtype=torch.long)
        with torch.inference_mode():
            first = model(sample)
            second = model(sample)
        self.assertTrue(torch.equal(first, second))

    def test_independent_batch_examples_do_not_share_memory(self):
        torch.manual_seed(9)
        model = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3).eval()
        first = torch.randint(0, 256, (1, 8), dtype=torch.long)
        second = torch.randint(0, 256, (1, 8), dtype=torch.long)
        with torch.inference_mode():
            separate_a = model(first)
            separate_b = model(second)
            together = model(torch.cat([first, second], dim=0))
        self.assertTrue(torch.allclose(separate_a, together[:1], atol=1e-6))
        self.assertTrue(torch.allclose(separate_b, together[1:], atol=1e-6))

    def test_parameter_budget_is_explicit_and_compact(self):
        model = SmaranamAdaptiveAssociativeField(context_length=32, width=48, memory_slots=8)
        report = model.parameter_report()
        self.assertEqual(report["parameter_bytes_fp32"], report["parameter_count"] * 4)
        self.assertLess(report["parameter_count"], 20000)

    def test_training_runs_from_scratch_and_reports_heldout_metrics(self):
        result = run(steps=4, width=12, memory_slots=3)
        self.assertEqual(result["model"], "SmaranamAdaptiveAssociativeField")
        self.assertEqual(result["initialization"], "random; no pretrained weights")
        self.assertEqual(result["steps"], 4)
        self.assertGreater(result["full_window_validation"]["evaluated_bytes"], 0)
        self.assertGreater(result["parameter_count"], 0)

if __name__ == "__main__":
    unittest.main()
