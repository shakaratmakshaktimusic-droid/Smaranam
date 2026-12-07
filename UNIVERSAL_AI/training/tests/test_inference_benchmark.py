import unittest
from training.inference_benchmark import benchmark

class InferenceBenchmarkTests(unittest.TestCase):
    def test_compares_all_candidates_and_reports_generation(self):
        result = benchmark(context_length=8, warmup=2, iterations=10, generated_bytes=2)
        self.assertEqual(result["status"], "host_cpu_comparison_not_android_measurement")
        self.assertEqual([item["model"] for item in result["results"]],
                         ["ByteContextMLP", "ByteGRULanguageModel", "ByteConvLanguageModel",
                          "SmaranamAdaptiveAssociativeField"])
        for item in result["results"]:
            self.assertGreater(item["parameter_count"], 0)
            self.assertEqual(item["parameter_bytes_fp32"], item["parameter_count"] * 4)
            self.assertGreater(item["forward_latency_ms_median"], 0)
            self.assertGreater(item["generation_bytes_per_second"], 0)
            self.assertEqual(item["generated_shape"], [1, 10])
            self.assertIn("process_peak_rss_kib", item)
        saaf = result["results"][-1]
        self.assertGreater(saaf["streaming_generation_bytes_per_second"], 0)
        self.assertEqual(saaf["streaming_generated_shape"], [1, 10])

    def test_rejects_invalid_protocol(self):
        with self.assertRaises(ValueError):
            benchmark(context_length=4)

if __name__ == "__main__":
    unittest.main()
