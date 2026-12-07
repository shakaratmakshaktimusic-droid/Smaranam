import unittest

from training.inference_benchmark import benchmark


class InferenceBenchmarkTests(unittest.TestCase):
    def test_cpu_inference_probe_reports_valid_latency_and_shape(self):
        result = benchmark(context_length=8, warmup=2, iterations=10)
        self.assertEqual(result["output_shape"], [1, 256])
        self.assertEqual(result["batch_size"], 1)
        self.assertGreater(result["parameter_count"], 0)
        self.assertGreater(result["latency_ms_median"], 0)
        self.assertGreaterEqual(result["latency_ms_p95"], result["latency_ms_median"])


if __name__ == "__main__":
    unittest.main()
