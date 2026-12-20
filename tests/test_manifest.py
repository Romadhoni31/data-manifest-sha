import tempfile
import unittest
from pathlib import Path
from manifest import build_manifest


class ManifestTest(unittest.TestCase):
    def test_manifest_includes_hash_and_rows(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "snap.csv"
            p.write_text("id,val\n1,10\n2,20\n", encoding="utf-8")
            out = build_manifest([str(p)])
            entry = out["files"][0]
            self.assertEqual(len(entry["sha256"]), 64)
            self.assertEqual(entry["rows"], 2)


if __name__ == "__main__":
    unittest.main()
