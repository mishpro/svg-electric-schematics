"""Build every shipped example and check the results.

Run with:  python3 -m unittest discover -s tests -v
"""
import pathlib
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]
EXAMPLES = ["divider", "rc-regulator", "i2c-sensor"]


class ExampleTests(unittest.TestCase):
    def test_examples_build_and_validate(self):
        for name in EXAMPLES:
            with self.subTest(example=name):
                script = ROOT / "examples" / name / "build.py"
                proc = subprocess.run([sys.executable, str(script)],
                                      capture_output=True, text=True, timeout=120)
                self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
                out = ROOT / "examples" / name / "out.svg"
                self.assertTrue(out.exists(), out)
                ET.parse(out)                       # well-formed SVG
                svg = out.read_text(encoding="utf-8")
                self.assertIn("<svg", svg)
                self.assertGreater(len(svg), 500, "suspiciously small sheet")


if __name__ == "__main__":
    unittest.main()
