"""Exercise draft rendering and reject bad screenshot evidence."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from docx import Document
from PIL import Image

SCRIPT = Path(__file__).resolve().parents[1] / "skills/process-documenter/scripts/manual.py"


class ManualTest(unittest.TestCase):
    def test_order_and_rejections(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            manifest = root / "input.json"
            out = root / "draft.docx"
            for name, colour in [("a.png", "red"), ("b.png", "blue")]:
                Image.new("RGB", (100, 60), colour).save(root / name)

            def run(names):
                steps = [dict(action="Select", caption=name, image=name, expected="Open", exception="Retry")
                         for name in names]
                manifest.write_text(json.dumps(dict(title="Test", context="Practice", steps=steps)), encoding="utf-8")
                return subprocess.run([sys.executable, str(SCRIPT), str(manifest), str(out)], capture_output=True)

            for names in ([], ["a.png", "missing.png"], ["a.png", "a.png"], ["../a.png"]):
                self.assertNotEqual(run(names).returncode, 0)
                self.assertFalse(out.exists())
            self.assertEqual(run(["b.png", "a.png"]).returncode, 0)
            doc = Document(out)
            self.assertEqual(len(doc.inline_shapes), 2)
            self.assertEqual([p.text for p in doc.paragraphs if p.style.name == "Caption"],
                             ["b.png — b.png", "a.png — a.png"])
            for shape, name in zip(doc.inline_shapes, ["b.png", "a.png"]):
                ref = shape._inline.graphic.graphicData.pic.blipFill.blip.embed
                self.assertEqual(doc.part.related_parts[ref].blob, (root / name).read_bytes())
            self.assertNotEqual(run(["a.png"]).returncode, 0)


if __name__ == "__main__":
    unittest.main()
