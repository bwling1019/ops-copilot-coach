"""Draw a process as a swimlane diagram: PNG (matplotlib) + editable PowerPoint (python-pptx).

Input JSON (file path or inline):
{"diagrams": [
  {"title": "Today", "steps": [
     {"lane": "Ops analyst", "text": "Download 3 CSVs", "tag": "manual", "hotspot": true},
     {"lane": "Copilot skill", "text": "Reconcile + breaks", "tag": "ai"}]}]}
Tags: manual | ai | auto | removed | system. Steps are drawn left to right in the order given; lanes in
order of first use. Usage: python draw_process.py SPEC.json --out NAME   (writes NAME.png per diagram
as NAME-1.png, NAME-2.png..., and one NAME.pptx with a slide per diagram). --selftest checks itself.
"""
import argparse, json, sys, textwrap
from pathlib import Path

COLOURS = {  # fill, label in legend
    "manual": ("#FCE4C4", "Person does it"),
    "ai": ("#D6E4FF", "Copilot / skill / agent"),
    "auto": ("#D5F0DC", "Flow runs it (automatic)"),
    "system": ("#E6E6E6", "Existing system / file"),
    "removed": ("#FFFFFF", "Step removed"),
}
MAX_STEPS = 14


def fail(msg):
    sys.exit(f"ERROR: {msg}")


def load(spec):
    try:
        data = json.loads(Path(spec).read_text(encoding="utf-8")) if Path(spec).exists() else json.loads(spec)
    except (json.JSONDecodeError, OSError) as e:
        fail(f"could not read the diagram description ({e}).")
    diagrams = data.get("diagrams") if isinstance(data, dict) else None
    if not diagrams:
        fail('the description needs a "diagrams" list.')
    for d in diagrams:
        steps = d.get("steps") or fail(f'diagram "{d.get("title", "?")}" has no steps.')
        if len(steps) > MAX_STEPS:
            fail(f'diagram "{d.get("title")}" has {len(steps)} steps; keep it to {MAX_STEPS} or split it.')
        for s in steps:
            if not s.get("lane") or not s.get("text"):
                fail(f"every step needs a lane and a text: {s}")
            if s.get("tag", "manual") not in COLOURS:
                fail(f'unknown tag "{s.get("tag")}"; use one of {", ".join(COLOURS)}.')
    return diagrams


def layout(d):
    lanes = list(dict.fromkeys(s["lane"] for s in d["steps"]))
    return lanes, [(i, lanes.index(s["lane"]), s) for i, s in enumerate(d["steps"])]


def png(d, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyBboxPatch
    lanes, boxes = layout(d)
    n = len(d["steps"])
    fig, ax = plt.subplots(figsize=(max(8, 2.1 * n + 2), 1.5 * len(lanes) + 1.6))
    ax.set_xlim(-2.3, n * 2); ax.set_ylim(-len(lanes) * 1.5 + 0.2, 0.9); ax.axis("off")
    for li, lane in enumerate(lanes):
        y = -li * 1.5
        ax.axhspan(y - 0.75, y + 0.75, color="#F7F7F7" if li % 2 else "#FFFFFF", zorder=0)
        ax.text(-2.2, y, "\n".join(textwrap.wrap(lane, 12)), va="center", fontsize=9, weight="bold")
    centres = []
    for i, li, s in boxes:
        x, y = i * 2 + 0.2, -li * 1.5
        tag = s.get("tag", "manual")
        ax.add_patch(FancyBboxPatch((x - 0.8, y - 0.5), 1.6, 1.0, boxstyle="round,pad=0.05",
                                    fc=COLOURS[tag][0], ec="#C00000" if s.get("hotspot") else "#555555",
                                    lw=2.5 if s.get("hotspot") else 1, ls="--" if tag == "removed" else "-"))
        label = "\n".join(textwrap.wrap(s["text"], 16)[:4]) + ("\n(!)" if s.get("hotspot") else "")
        ax.text(x, y, label, ha="center", va="center", fontsize=8,
                color="#888888" if tag == "removed" else "black")
        centres.append(None if tag == "removed" else (x, y))  # removed steps sit outside the arrow chain
    live = [c for c in centres if c]
    for (x1, y1), (x2, y2) in zip(live, live[1:]):
        ax.annotate("", xy=(x2 - 0.85, y2), xytext=(x1 + 0.85, y1),
                    arrowprops=dict(arrowstyle="->", color="#333333", connectionstyle="arc3,rad=0"))
    used = list(dict.fromkeys(s.get("tag", "manual") for s in d["steps"]))
    from matplotlib.patches import Patch
    handles = [Patch(fc=COLOURS[t][0], ec="#555555", label=COLOURS[t][1]) for t in used]
    if any(s.get("hotspot") for s in d["steps"]):
        handles.append(Patch(fc="white", ec="#C00000", lw=2.5, label="Pain point (!)"))
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0), ncol=len(handles), fontsize=8, frameon=False)
    ax.set_title(d.get("title", ""), loc="left", fontsize=12, weight="bold")
    fig.savefig(path, dpi=150, bbox_inches="tight"); plt.close(fig)


def pptx(diagrams, path):
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
    rgb = lambda h: RGBColor.from_string(h.lstrip("#"))
    prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.33), Inches(7.5)
    for d in diagrams:
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        lanes, boxes = layout(d)
        n = len(d["steps"])
        col = min(1.6, 11.3 / n); row = min(1.3, 5.6 / len(lanes))
        bw, bh = col * 0.82, row * 0.7
        t = slide.shapes.add_textbox(Inches(0.3), Inches(0.2), Inches(12), Inches(0.5))
        t.text_frame.text = d.get("title", ""); t.text_frame.paragraphs[0].font.size = Pt(22); t.text_frame.paragraphs[0].font.bold = True
        for li, lane in enumerate(lanes):
            lb = slide.shapes.add_textbox(Inches(0.2), Inches(0.9 + li * row + row / 2 - 0.2), Inches(1.6), Inches(0.4))
            lb.text_frame.text = lane; lb.text_frame.word_wrap = True; lb.text_frame.paragraphs[0].font.size = Pt(11); lb.text_frame.paragraphs[0].font.bold = True
        shapes = []
        for i, li, s in boxes:
            tag = s.get("tag", "manual")
            shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.9 + i * col), Inches(0.9 + li * row + (row - bh) / 2), Inches(bw), Inches(bh))
            shp.fill.solid(); shp.fill.fore_color.rgb = rgb(COLOURS[tag][0])
            shp.line.color.rgb = rgb("#C00000" if s.get("hotspot") else "#555555"); shp.line.width = Pt(2.5 if s.get("hotspot") else 1)
            tf = shp.text_frame; tf.word_wrap = True; tf.text = s["text"] + (" (!)" if s.get("hotspot") else "")
            for p in tf.paragraphs:
                p.font.size = Pt(10); p.font.color.rgb = rgb("#888888" if tag == "removed" else "#000000")
            shapes.append(None if tag == "removed" else shp)
        live = [s for s in shapes if s]
        for a, b in zip(live, live[1:]):
            c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, 0, 0, 0, 0)
            c.begin_connect(a, 3); c.end_connect(b, 1); c.line.color.rgb = rgb("#333333")
        used = list(dict.fromkeys(s.get("tag", "manual") for s in d["steps"]))
        lg = slide.shapes.add_textbox(Inches(0.3), Inches(6.9), Inches(12.5), Inches(0.4))
        lg.text_frame.text = "Colours: " + " | ".join(COLOURS[t][1] for t in used) + "   Red border (!) = pain point"
        lg.text_frame.paragraphs[0].font.size = Pt(10)
    prs.save(path)


def run(spec, out):
    diagrams = load(spec)
    out = Path(out); out.parent.mkdir(parents=True, exist_ok=True)
    pngs = []
    for k, d in enumerate(diagrams, 1):
        p = out.with_name(f"{out.stem}-{k}.png"); png(d, p); pngs.append(p)
    pptx(diagrams, out.with_suffix(".pptx"))
    for p in pngs:
        print(f"Saved {p.name}")
    print(f"Saved {out.with_suffix('.pptx').name} (editable: one slide per diagram)")
    return pngs, out.with_suffix(".pptx")


def selftest():
    import tempfile
    spec = {"diagrams": [
        {"title": "Today", "steps": [
            {"lane": "Ops analyst", "text": "Download 3 CSVs from admin system", "tag": "manual"},
            {"lane": "Ops analyst", "text": "Copy columns into workbook", "tag": "manual", "hotspot": True},
            {"lane": "Excel macros", "text": "Dedupe, match, format", "tag": "system"},
            {"lane": "Ops analyst", "text": "Paste table into email", "tag": "manual"}]},
        {"title": "Proposed", "steps": [
            {"lane": "Ops analyst", "text": "Save 3 CSVs to set folder", "tag": "manual"},
            {"lane": "Copilot skill", "text": "Reconcile, breaks table", "tag": "ai"},
            {"lane": "Ops analyst", "text": "Copy columns", "tag": "removed"},
            {"lane": "Power Automate", "text": "Email summary to 8 people", "tag": "auto"}]}]}
    with tempfile.TemporaryDirectory() as tmp:
        pngs, deck = run(json.dumps(spec), Path(tmp) / "case")
        assert len(pngs) == 2 and all(p.stat().st_size > 5000 for p in pngs)
        from pptx import Presentation
        assert len(Presentation(deck).slides) == 2
        for bad in ('{"diagrams": []}', '{"diagrams":[{"title":"x","steps":[{"lane":"a","text":"b","tag":"zzz"}]}]}', "not json"):
            try:
                load(bad); raise AssertionError(f"accepted bad spec {bad}")
            except SystemExit as e:
                assert str(e).startswith("ERROR"), e
    print("SELFTEST PASSED")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("spec", nargs="?"); ap.add_argument("--out", default="process-diagram"); ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
    elif not a.spec:
        fail("give the diagram description (JSON file or text).")
    else:
        run(a.spec, a.out)
