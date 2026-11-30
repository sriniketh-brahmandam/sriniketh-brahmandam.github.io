import json
import tempfile
import unittest
from pathlib import Path
from projects.healthcare.pipeline import run

SOURCE = Path(__file__).resolve().parents[1] / "projects/healthcare/synthetic.json"
class HealthcareTest(unittest.TestCase):
    def test_replay_and_reconciliation(self):
        with tempfile.TemporaryDirectory() as d:
            db = Path(d)/"test.db"
            first = run(SOURCE,db)
            self.assertEqual(first["changed"],4)
            self.assertEqual(sum(first["resource_counts"].values()),4)
            self.assertEqual(run(SOURCE,db)["changed"],0)
    def test_orphan_rollback(self):
        with tempfile.TemporaryDirectory() as d:
            db = Path(d)/"test.db"
            bad = Path(d)/"bad.json"
            records = json.loads(SOURCE.read_text())
            records[1]["subject"]["reference"]="Patient/missing"
            bad.write_text(json.dumps(records))
            with self.assertRaises(ValueError):
                run(bad,db)
            self.assertEqual(run(SOURCE,db)["changed"],4)
