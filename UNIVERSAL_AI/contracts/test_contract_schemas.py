import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ContractSchemaTests(unittest.TestCase):
    def test_module_manifest_schema_is_valid_json(self):
        schema = json.loads((ROOT / "contracts" / "module-manifest.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertIn("module_id", schema["required"])
        self.assertIn("resource_ceiling", schema["properties"])

    def test_request_and_result_contracts_are_valid_json(self):
        for filename in ("request.schema.json", "result.schema.json"):
            schema = json.loads((ROOT / "contracts" / filename).read_text(encoding="utf-8"))
            self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
            self.assertTrue(schema["required"])

    def test_benchmark_result_schema_is_valid_json(self):
        schema = json.loads((ROOT / "benchmarks" / "result.schema.json").read_text(encoding="utf-8"))
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertIn("measurements", schema["properties"])

if __name__ == "__main__":
    unittest.main()
