import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class ScaffoldTests(unittest.TestCase):
    def test_required_documents(self):
        for path in ('README.md', 'CHARTER.md', 'IDENTITY.md', 'BOOTSTRAP.md', 'EVOLUTION.md', 'tests/BEHAVIOURAL.md'):
            self.assertTrue((ROOT / path).is_file(), path)

    def test_protocol_registry(self):
        records = json.loads((ROOT / 'protocols/REGISTRY.json').read_text())['protocols']
        self.assertEqual(len(records), len({r['id'] for r in records}))
        for record in records:
            target = (ROOT / record['file']).resolve()
            self.assertIn(ROOT, target.parents)
            self.assertTrue(target.is_file())
            self.assertIn(record['status'], {'initial-agreed', 'provisional-summary'})

    def test_example_is_synthetic(self):
        record = json.loads((ROOT / 'templates/record.json').read_text())
        self.assertEqual(record['classification'], 'public-safe-synthetic')
        self.assertEqual(record['evidence'], [])

if __name__ == '__main__':
    unittest.main()
