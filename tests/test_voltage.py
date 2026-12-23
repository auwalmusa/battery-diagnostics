import csv
import gzip
import hashlib
import io
import json
import unittest
from pathlib import Path

from diagnostics.voltage import CELLS, FIELDS, analyse, check, window

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def sample():
    return {"Timestamp": "2018-08-12 12:00:00", "U_Battery": "26.400",
            "I_Battery": "0", **dict.fromkeys(CELLS, "3.300")}


class VoltageTests(unittest.TestCase):
    def test_balanced_pack(self):
        self.assertEqual(check(sample())["residual_mV"], 0)

    def test_isolated_reading_change(self):
        row = sample()
        row["U_Cell_1"] = "1.300"
        result = check(row)
        self.assertEqual(result["residual_mV"], 2000)
        self.assertEqual(result["implied_cell_1_mV"], 3300)

    def test_matched_drop_keeps_residual_zero(self):
        # The residual alone cannot rule out a real cell voltage change.
        row = sample()
        row.update(U_Cell_1="1.300", U_Battery="24.400")
        self.assertEqual(check(row)["residual_mV"], 0)

    def test_negative_residual_keeps_sign(self):
        row = sample()
        row["U_Battery"] = "26.398"
        self.assertEqual(check(row)["residual_mV"], -2)

    def test_missing_or_invalid_signals(self):
        for key, bad in [("U_Cell_2", ""), ("U_Cell_7", "NaN"),
                         ("I_Battery", "inf"), ("U_Battery", "26.4001")]:
            with self.subTest(key=key), self.assertRaises(ValueError):
                check({**sample(), key: bad})

    def test_duplicate_or_gap(self):
        for second in ["12:00:00", "12:00:10"]:
            buf = io.StringIO()
            writer = csv.DictWriter(buf, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerow(sample())
            writer.writerow({**sample(), "Timestamp": "2018-08-12 " + second})
            buf.seek(0)
            with self.assertRaisesRegex(ValueError, "gaps and duplicates"):
                list(window(csv.DictReader(buf)))

    def test_missing_channel(self):
        with self.assertRaisesRegex(ValueError, "columns"):
            list(window(csv.DictReader(io.StringIO("Timestamp,U_Battery\n"))))

    def test_incomplete_window(self):
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            list(window(csv.DictReader(io.StringIO(",".join(FIELDS) + "\n"))))

    def test_example_integrity(self):
        with gzip.open(EXAMPLES / "system14.csv.gz", "rb") as f:
            digest = hashlib.sha256(f.read()).hexdigest()
        self.assertEqual(digest, "b7ffcc07832065d064ab9ba0ca34b39d8188cf5007a4ad0932677b0d4fe29364")

    def test_field_case(self):
        rows, summary = analyse(EXAMPLES / "system14.csv.gz")
        expected = json.loads((EXAMPLES / "expected.json").read_text(encoding="utf-8"))
        self.assertEqual(summary, expected)
        self.assertEqual(len(rows), 17281)
        self.assertEqual(summary["first_minimum"]["residual_mV"], 2676)
        self.assertEqual(summary["first_minimum"]["timestamp"], "2018-08-13 03:01:15")
        self.assertEqual(summary["baseline_median_abs_residual_mV"], 1)
