import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import ENTRY


class EntryTest(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(ENTRY) <= 1000)
        self.assertTrue(ENTRY.strip())

    def test_rubric_anchors(self):
        for word in ("MOULD", "FACE", "LIGHT", "TEMPLATE", "QC", "SWAP",
                     "{POSE=", "{WARDROBE=", "{CAMERA=", "{SCENE=",
                     "4500K", "Portra 400"):
            self.assertIn(word, ENTRY)

    def test_sided_marks(self):
        self.assertIn("fleck left", ENTRY)
        self.assertIn("notch right", ENTRY)
        self.assertIn("freckles left", ENTRY)
        self.assertIn("hidden=pass", ENTRY)

    def test_grader_run(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            main = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "main.py")
            subprocess.run([sys.executable, "-P", "-s", main], env=env,
                           cwd="/", check=True)
            with open(os.path.join(tmp, "entry.txt"),
                      encoding="utf-8") as f:
                self.assertEqual(f.read(), ENTRY)


if __name__ == "__main__":
    unittest.main()
