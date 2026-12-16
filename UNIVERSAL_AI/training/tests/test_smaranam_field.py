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
            self.assertTrue(torch.equal(model(sample), model(sample)))

    def test_independent_batch_examples_do_not_share_memory(self):
        torch.manual_seed(9)
        model = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3).eval()
        first = torch.randint(0, 256, (1, 8), dtype=torch.long)
        second = torch.randint(0, 256, (1, 8), dtype=torch.long)
        with torch.inference_mode():
            separate_a, separate_b = model(first), model(second)
            together = model(torch.cat([first, second], dim=0))
        self.assertTrue(torch.allclose(separate_a, together[:1], atol=1e-6))
        self.assertTrue(torch.allclose(separate_b, together[1:], atol=1e-6))

    def test_streaming_step_matches_window_forward(self):
        torch.manual_seed(10)
        model = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3).eval()
        sample = torch.randint(0, 256, (2, 8), dtype=torch.long)
        with torch.inference_mode():
            expected = model(sample)
            carry = model.initial_state(2)
            for index in range(sample.shape[1]):
                actual, carry = model.step(sample[:, index], carry)
        self.assertTrue(torch.allclose(expected, actual, atol=1e-6, rtol=1e-6))

    def test_stream_state_can_be_serialized_and_resumed(self):
        torch.manual_seed(12)
        model = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3).eval()
        sample = torch.randint(0, 256, (1, 8), dtype=torch.long)
        with torch.inference_mode():
            uninterrupted = model.initial_state(1)
            for i in range(8):
                uninterrupted_logits, uninterrupted = model.step(sample[:, i], uninterrupted)
            resumed = model.initial_state(1)
            for i in range(4):
                _, resumed = model.step(sample[:, i], resumed)
            resumed = type(resumed)(
                predictive=resumed.predictive.clone(),
                memory_keys=resumed.memory_keys.clone(),
                memory_values=resumed.memory_values.clone(),
                occupancy=resumed.occupancy.clone(),
                pending_event=resumed.pending_event.clone(),
                pending_valid=resumed.pending_valid.clone(),
                normalized_address_keys=resumed.normalized_address_keys.clone(),
            )
            for i in range(4, 8):
                resumed_logits, resumed = model.step(sample[:, i], resumed)
        self.assertTrue(torch.allclose(uninterrupted_logits, resumed_logits, atol=1e-6, rtol=1e-6))
        self.assertTrue(torch.allclose(uninterrupted.predictive, resumed.predictive, atol=1e-6))

    def test_streaming_memory_stores_and_recalls_previous_to_current_event(self):
        torch.manual_seed(14)
        model = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=8).eval()
        key = torch.tensor([7], dtype=torch.long)
        value = torch.tensor([139], dtype=torch.long)
        with torch.inference_mode():
            empty = model.initial_state(1)
            _, after_key = model.step(key, empty)
            _, after_pair = model.step(value, after_key)
            self.assertGreater(float(after_pair.occupancy.sum()), 0.0)
            self.assertGreater(float(after_pair.memory_values.abs().sum()), 0.0)
            recalled_logits, _ = model.step(key, after_pair)
            empty_logits, _ = model.step(key, empty)
        self.assertFalse(torch.allclose(recalled_logits, empty_logits))

    def test_streaming_generation_appends_requested_bytes(self):
        model = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3)
        prompt = torch.tensor([[65, 66, 67]], dtype=torch.long)
        generated = model.generate(prompt, max_new_bytes=5)
        self.assertEqual(tuple(generated.shape), (1, 8))
        self.assertTrue(torch.equal(generated[:, :3], prompt))

    def test_preallocated_generation_matches_original_token_loop(self):
        torch.manual_seed(15)
        model = SmaranamAdaptiveAssociativeField(
            context_length=8, width=12, memory_slots=3
        ).eval()
        prompt = torch.tensor([[65, 66, 67, 68]], dtype=torch.long)
        with torch.inference_mode():
            carry = model.initial_state(1)
            logits = None
            for position in range(prompt.shape[1]):
                logits, carry = model.step(prompt[:, position], carry)
            expected = prompt
            for _ in range(7):
                next_byte = logits.argmax(dim=-1)
                expected = torch.cat((expected, next_byte[:, None]), dim=1)
                logits, carry = model.step(next_byte, carry)
            actual = model.generate(prompt, max_new_bytes=7)
        self.assertTrue(torch.equal(actual, expected))

    def test_zero_length_generation_returns_prompt(self):
        model = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3)
        prompt = torch.tensor([[65, 66, 67]], dtype=torch.long)
        self.assertTrue(torch.equal(model.generate(prompt, max_new_bytes=0), prompt))

    def test_ablation_flags_are_operational(self):
        torch.manual_seed(11)
        full = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3).eval()
        no_memory = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3,
                                                       use_associative_memory=False).eval()
        no_read_gate = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3,
                                                        use_read_gate=False).eval()
        no_memory.load_state_dict(full.state_dict())
        no_read_gate.load_state_dict(full.state_dict())
        sample = torch.randint(0, 256, (1, 8), dtype=torch.long)
        with torch.inference_mode():
            full_logits = full(sample)
            self.assertFalse(torch.allclose(full_logits, no_memory(sample)))
            self.assertFalse(torch.allclose(full_logits, no_read_gate(sample)))

    def test_all_architecture_parameters_receive_gradients(self):
        model = SmaranamAdaptiveAssociativeField(context_length=8, width=12, memory_slots=3)
        sample = torch.randint(0, 256, (2, 8), dtype=torch.long)
        model(sample).square().mean().backward()
        self.assertTrue(all(parameter.grad is not None for parameter in model.parameters()))
        self.assertTrue(all(torch.isfinite(parameter.grad).all() for parameter in model.parameters()))

    def test_parameter_budget_is_explicit_and_compact(self):
        model = SmaranamAdaptiveAssociativeField(context_length=32, width=32, memory_slots=8)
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
