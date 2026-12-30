import codecs
import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from csv_encoding_sniffer import check

ROOT = Path(__file__).parent


class DiagnosticTests(unittest.TestCase):
    def test_encodings(self):
        for codec, label in [("utf-8", "UTF-8"), ("utf-8-sig", "UTF-8 BOM"),
                             ("cp932", "CP932")]:
            with self.subTest(codec=codec):
                self.assertEqual(check("商品,個数".encode(codec), ".csv"),
                                 f"{label} | CSV records=1 fields=2")

    def test_quotes_newlines_and_blank_lines(self):
        self.assertEqual(check(b'a,b\r\n\r\n"one,\ntwo",3\r\n', ".csv"),
                         "ASCII | CSV records=2 fields=2")

    def test_ragged(self):
        with self.assertRaisesRegex(ValueError, "record 2: expected 2 fields, got 1"):
            check(b"a,b\nx", ".csv")

    def test_open_quote(self):
        with self.assertRaises(csv.Error):
            check(b'a,"unfinished', ".csv")

    def test_unusable_input(self):
        for data in (b"", b" \n", b"\0", b"\x81", codecs.BOM_UTF8 + b"\x82\xa0"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data, ".csv")

    def test_json(self):
        self.assertEqual(check(b'[1, null]', ".JSON"), "ASCII | JSON OK")
        for data in (b'{"x":}', b"[1,]", b"NaN", b"Infinity"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                check(data, ".json")

    def run_cli(self, name):
        return subprocess.run([sys.executable, "csv_encoding_sniffer.py", name],
                              cwd=ROOT, capture_output=True, text=True)

    def test_examples(self):
        for suffix, result in [("csv", "CSV records=3 fields=3"), ("json", "JSON OK")]:
            proc = self.run_cli(f"examples/menu.{suffix}")
            self.assertEqual(proc.returncode, 0, proc.stderr)
            self.assertEqual(proc.stdout, f"UTF-8 | {result}\n")

    def test_bad_input_exit_and_privacy(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as folder:
            path = Path(folder) / "bad.csv"
            path.write_bytes(b"a,b\nprivate")
            proc = self.run_cli(path)
            self.assertEqual(proc.returncode, 1)
            self.assertEqual(proc.stdout, "")
            self.assertEqual(proc.stderr, "error: record 2: expected 2 fields, got 1\n")

    def test_read_error(self):
        proc = self.run_cli("examples")
        self.assertEqual(proc.returncode, 2)
        self.assertEqual(proc.stdout, "")


if __name__ == "__main__":
    unittest.main()
