import json
import unittest
from kernel.protocols import validate_registry
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ScaffoldTests(unittest.TestCase):
    def test_required_documents(self):
        for path in ('README.md', 'CHARTER.md', 'IDENTITY.md', 'BOOTSTRAP.md', 'EVOLUTION.md', 'tests/BEHAVIOURAL.md'):
            self.assertTrue((ROOT / path).is_file(), path)

    def test_protocol_registry(self):
        registry = json.loads((ROOT / 'protocols/REGISTRY.json').read_text())
        ledger = json.loads((ROOT / 'corrections/ledger.json').read_text())
        self.assertEqual(validate_registry(registry, ledger, ROOT), registry)

    def test_example_is_synthetic(self):
        record = json.loads((ROOT / 'templates/record.json').read_text())
        self.assertEqual(record['classification'], 'public-safe-synthetic')
        self.assertEqual(record['evidence'], [])

if __name__ == '__main__':
    unittest.main()
