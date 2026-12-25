import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "csv_quality.py"


class CsvQualityTests(unittest.TestCase):
    def run_summary(self, raw):
        with tempfile.TemporaryDirectory() as directory:
            data = Path(directory) / "Data"
            data.mkdir()
            (data / "customers_raw.csv").write_text(raw, encoding="utf-8")
            for version in ("clean", "features"):
                (data / f"customers_{version}.csv").write_text(
                    "id,note\n2,ok\n", encoding="utf-8"
                )
            return subprocess.run(
                [sys.executable, str(SCRIPT)],
                cwd=directory,
                capture_output=True,
                text=True,
                check=False,
            )

    def test_counts_quoted_records_and_blank_fields(self):
        result = self.run_summary('\ufeffid,note\n1,"private,\ntext"\n2,  \n3,\n')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout.splitlines(),
            [
                "file\trows\tcolumns\tblank_fields\twrong_width_rows",
                "customers_raw.csv\t3\t2\t2\t0",
                "customers_clean.csv\t1\t2\t0\t0",
                "customers_features.csv\t1\t2\t0\t0",
            ],
        )

    def test_wrong_width_rows_fail_without_counting_their_fields(self):
        result = self.run_summary("id,note\n1\n2,,extra\n3,\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("customers_raw.csv\t3\t2\t1\t2", result.stdout)

    def test_invalid_csv_fails_without_printing_values(self):
        result = self.run_summary('id,note\n1,"private text\n')
        self.assertEqual(result.returncode, 1)
        self.assertIn("customers_raw.csv:", result.stderr)
        self.assertNotIn("private text", result.stdout + result.stderr)
        self.assertIn("customers_features.csv\t1\t2\t0\t0", result.stdout)
