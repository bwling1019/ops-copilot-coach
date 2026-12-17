"""Assemble an illustrated draft from already reviewed synthetic screenshots."""
import json
import sys
from io import BytesIO
from pathlib import Path

from docx import Document
from docx.shared import Inches
from PIL import Image


def build(manifest, output):
    data = json.loads(manifest.read_text(encoding="utf-8"))
    if not data["steps"] or output.suffix.lower() != ".docx":
        raise ValueError("Provide steps and a new Word document name.")
    doc = Document()
    doc.add_heading(data["title"], 0)
    doc.add_paragraph("Draft · pending operator and owner review")
    doc.add_paragraph(data["context"])
    seen = set()
    for number, step in enumerate(data["steps"], 1):
        name = step["image"]
        path = manifest.parent / name
        if (not name or "/" in name or chr(92) in name or ":" in name or path.is_symlink()
                or path.resolve().parent != manifest.resolve().parent or name.casefold() in seen
                or path.suffix.lower() not in {".jpg", ".jpeg", ".png"}):
            raise ValueError("Supply distinct local PNG or JPEG filenames.")
        seen.add(name.casefold())
        if any(not step[key].strip() for key in ("action", "caption", "expected", "exception")):
            raise ValueError("Complete the action, caption, expected result and exception.")
        with Image.open(path, formats=("PNG", "JPEG")) as image:
            image.verify()
            width, height = image.size
        doc.add_page_break()
        doc.add_heading(f"{number}. {step['action']}", 1)
        scale = min(6 / width, 5 / height)
        doc.add_picture(str(path), width=Inches(width * scale), height=Inches(height * scale))
        doc.add_paragraph(f"{name} — {step['caption']}", style="Caption")
        doc.add_paragraph("Expected result — " + step["expected"])
        doc.add_paragraph("If it differs — " + step["exception"])
    stream = BytesIO()
    doc.save(stream)
    with output.open("xb") as handle:
        handle.write(stream.getvalue())


if __name__ == "__main__":
    try:
        build(Path(sys.argv[1]), Path(sys.argv[2]))
    except (IndexError, KeyError, OSError, ValueError, TypeError, AttributeError):
        sys.exit("Could not create the draft. Check the step fields, image order and filenames, and use a new output name.")
