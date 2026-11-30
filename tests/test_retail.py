import tempfile
import unittest
from pathlib import Path
from projects.retail.pipeline import run

class RetailTest(unittest.TestCase):
    def test_aggregation_and_repeatability(self):
        source = Path(__file__).resolve().parents[1] / "projects/retail/orders.csv"
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "retail.db"
            expected = [("books", 2500), ("tech", 3000)]
            self.assertEqual(run(source, target), expected)
            self.assertEqual(run(source, target), expected)
