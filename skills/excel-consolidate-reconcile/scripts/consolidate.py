"""Combine several Excel / CSV files into one table and reconcile it against an optional control file.

Usage:
  python consolidate.py --inspect FILE [FILE ...]
  python consolidate.py FILE [FILE ...] --mapping map.json [--key FIELD] [--amount FIELD]
         [--control FILE] [--tol 0.01] [--sheet "Jan,!Summary"] [--keep-all] [--out result.xlsx]
  python consolidate.py FILE [FILE ...] --keep "Policy ID,Region,Premium Amount" --key "Policy ID" --amount "Premium Amount"
  python consolidate.py --selftest

Mapping JSON: {"Policy ID": ["Policy ID", "Policy No"], "Premium Amount": ["Premium Amount", "Prem Amt"],
               "_control": {"Policy ID": ["Ref"], "Premium Amount": ["GL Amount"]}}
  Field name -> ordered candidate headers (first found wins). Headers are matched ignoring case, spaces,
  punctuation and '*'. Only mapped (or --keep) columns are kept, unless --keep-all is given.
  "_control" is optional and gives the control file's own candidate headers for the key and amount fields.

Reads xlsx / xlsm / xls / csv / txt. pandas + openpyxl only, no network. Never converts units: it only reports them.
Any problem it cannot work around stops the run with a plain message and no output workbook is written.
"""
import argparse
import contextlib
import csv
import datetime as dt
import difflib
import io
import json
import math
import os
import re
import sys
import tempfile
from pathlib import Path

try:
    import pandas as pd
    from openpyxl import Workbook, load_workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
except ImportError as e:  # pragma: no cover
    sys.exit(f"ERROR: this script needs pandas and openpyxl ({e}).")

MAX_HEADERS_SHOWN = 40
MAX_EXCEL_ROWS = 1_048_000
PERSONAL_WORDS = {"name", "surname", "firstname", "lastname", "email", "phone", "mobile", "address", "dob",
                  "birth", "birthdate", "ssn", "sin", "passport", "nric", "postcode", "zip"}


class UserError(Exception):
    """A problem the user can fix; shown as a plain message."""


# --------------------------------------------------------------------------- small helpers
def norm(s):
    return re.sub(r"[\W_]+", "", str(s).lower())


def present(v):
    if v is None:
        return False
    if isinstance(v, float) and math.isnan(v):
        return False
    try:
        if pd.isna(v):
            return False
    except (TypeError, ValueError):
        pass
    return str(v).strip() != ""


NUMLIKE = re.compile(r"^[\s$£€¥()\-+.,%\d]+$")


def parse_amount(v):
    """Return (value, status) where status is ok / empty / bad. Never guesses ambiguous formats."""
    if not present(v):
        return math.nan, "empty"
    if isinstance(v, bool):
        return math.nan, "bad"
    if isinstance(v, (int, float)):
        return float(v), "ok"
    if hasattr(v, "item") and not isinstance(v, (str, dt.date)):
        try:
            return float(v.item()), "ok"
        except (TypeError, ValueError):
            return math.nan, "bad"
    s = str(v).strip()
    if s in {"-", "--", "–", "—"}:
        return math.nan, "empty"
    neg = False
    if s.startswith("(") and s.endswith(")"):
        neg, s = True, s[1:-1]
    if s.endswith("-"):
        neg, s = True, s[:-1]
    s = re.sub(r"[^\d.,\-]", "", s)  # currency symbols, letters (CAD, USD), spaces
    if ("," in s and "." not in s and re.search(r",\d{1,2}$", s)) or (
            "," in s and "." in s and s.rfind(",") > s.rfind(".")):
        return math.nan, "bad"  # 1.234,56 or 12,5: could be a decimal comma, do not guess
    s = s.replace(",", "")
    try:
        x = float(s)
    except ValueError:
        return math.nan, "bad"
    return (-abs(x) if neg else x), "ok"


def clean_key(v):
    if not present(v):
        return None
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    s = str(v).strip()
    if re.fullmatch(r"\d+\.0+", s):
        s = s.split(".")[0]
    return s or None


def clean_cell(v):
    if v is None:
        return None
    if isinstance(v, float) and math.isnan(v):
        return None
    if v is pd.NaT:
        return None
    if hasattr(v, "item") and not isinstance(v, (str, dt.date)):
        v = v.item()
    if isinstance(v, str) and v.startswith("="):
        return "'" + v  # keep text that starts with = from turning into a formula
    return v


def money(x):
    return f"{x:,.2f}"


# --------------------------------------------------------------------------- reading files
def load_raw(path, sheet_rules):
    """Return {sheet_label: DataFrame(header=None)} for one file. Label '' for csv."""
    p = Path(path)
    if not p.exists():
        raise UserError(f"I can't find the file '{path}'. Check the name and that it was uploaded.")
    ext = p.suffix.lower()
    try:
        if ext in (".csv", ".txt", ".tsv"):
            data = p.read_bytes()
            try:
                text = data.decode("utf-8-sig")
            except UnicodeDecodeError:
                text = data.decode("cp1252", errors="replace")
            if not text.strip():
                raise UserError(f"'{p.name}' is empty.")
            try:
                delim = csv.Sniffer().sniff(text[:5000], delimiters=",;\t|").delimiter
            except csv.Error:
                delim = "\t" if ext == ".tsv" else ","
            rows = [[(c.strip() or None) for c in r] for r in csv.reader(io.StringIO(text, newline=""), delimiter=delim)]
            width = max((len(r) for r in rows), default=0)
            rows = [r + [None] * (width - len(r)) for r in rows]
            return {"": pd.DataFrame(rows, dtype=object)}
        if ext in (".xlsx", ".xlsm", ".xls"):
            sheets = pd.read_excel(p, sheet_name=None, header=None, dtype=object)
            return _filter_sheets(p, sheets, sheet_rules)
    except UserError:
        raise
    except ImportError:
        raise UserError(f"'{p.name}' is an old .xls file and this tool can't read that format. "
                        "Open it in Excel, Save As .xlsx, and upload that instead.")
    except Exception as e:
        raise UserError(f"I couldn't open '{p.name}' ({type(e).__name__}). It may be password-protected, damaged "
                        "or not really an Excel/CSV file. Re-save it as .xlsx or .csv without a password and try again.")
    raise UserError(f"'{p.name}': file type '{ext}' is not supported. Use .xlsx, .xlsm, .xls or .csv.")


def _filter_sheets(p, sheets, rules):
    inc = [r.casefold() for r in rules if not r.startswith("!")]
    exc = [r[1:].casefold() for r in rules if r.startswith("!")]
    out = {k: v for k, v in sheets.items() if k.casefold() not in exc and (not inc or k.casefold() in inc)}
    if not out:
        names = ", ".join(list(sheets)[:20])
        raise UserError(f"'{p.name}': none of the sheets match your --sheet choice. Sheets in the file: {names}.")
    return out


def find_header(df):
    """Position of the first row in the top 10 where >=50% of the filled width is text, else None."""
    head = df.head(10)
    counts = [sum(present(v) for v in r) for _, r in head.iterrows()]
    width = max(counts, default=0)
    if width == 0:
        return None
    for pos, (_, r) in enumerate(head.iterrows()):
        text = [v for v in r if present(v) and isinstance(v, str) and not NUMLIKE.match(v)]
        if text and len(text) / width >= 0.5:
            return pos
    return None


def unique_headers(vals):
    seen, out = {}, []
    for v in vals:
        h = str(v).strip() if present(v) else ""
        if not h:
            out.append(None)
            continue
        seen[h] = seen.get(h, 0) + 1
        out.append(h if seen[h] == 1 else f"{h} ({seen[h]})")
    return out


TOTAL_ROW = re.compile(r"^\s*(grand\s+|sub[\s-]*)?totals?\s*:?\s*$", re.I)


def match_headers(headers, mapping):
    """{field: dict(header, rank, candidate, closest)} - first candidate present wins."""
    lookup = {}
    for h in headers:
        if h and norm(h):
            lookup.setdefault(norm(h), h)
    res = {}
    for field, cands in mapping.items():
        hit = None
        for rank, c in enumerate(cands):
            if norm(c) in lookup:
                hit = dict(header=lookup[norm(c)], rank=rank, candidate=c, closest=None)
                break
        if hit is None:
            close = None
            for c in cands:
                m = difflib.get_close_matches(norm(c), list(lookup), n=1, cutoff=0.5)
                if m:
                    close = lookup[m[0]]
                    break
            hit = dict(header=None, rank=None, candidate=None, closest=close)
        res[field] = hit
    return res


def read_table(path, sheet_rules, mapping, key, amount, keep_all, label_prefix=""):
    """Read every data sheet of one file. Returns (frames, map_rows, notes, skipped)."""
    p = Path(path)
    raw = load_raw(path, sheet_rules)
    frames, map_rows, notes = [], [], []
    required = [f for f in (key, amount) if f]
    used_any = False
    for sheet, df in raw.items():
        label = label_prefix + (p.name if sheet == "" else f"{p.name} / {sheet}")
        pos = find_header(df)
        if pos is None:
            notes.append(f"Skipped {label}: no header row found in the first 10 rows.")
            continue
        headers = unique_headers(df.iloc[pos].tolist())
        found = match_headers(headers, mapping)
        hits = [f for f, m in found.items() if m["header"]]
        req_hits = [f for f in required if found[f]["header"]]
        if not hits or (required and not req_hits):
            notes.append(f"Skipped {label}: none of the mapped headers were found "
                         f"(header row {pos + 1}, {sum(1 for h in headers if h)} columns).")
            continue
        if required and len(req_hits) < len(required):
            gone = [f for f in required if not found[f]["header"]]
            hint = "; ".join(f"{f} (closest header: {found[f]['closest'] or 'none close'})" for f in gone)
            raise UserError(f"{label}: I can't find the required column(s): {hint}. "
                            "Tell me which header in that file holds it and I'll add it to the mapping.")
        used_any = True
        body = df.iloc[pos + 1:]
        body = body[body.apply(lambda r: any(present(v) for v in r), axis=1)]
        dropped = []
        keep_idx = []
        for idx, r in body.iterrows():
            first = next((v for v in r if present(v)), None)
            if isinstance(first, str) and TOTAL_ROW.match(first):
                dropped.append(first.strip())
            else:
                keep_idx.append(idx)
        body = body.loc[keep_idx]
        if dropped:
            notes.append(f"{label}: removed {len(dropped)} total row(s) ('{dropped[0]}') so they are not counted twice.")
        col_of = {h: i for i, h in enumerate(headers) if h}
        out = pd.DataFrame({"Source": label, "Source row": [i + 1 for i in body.index]}, index=body.index)
        bad_rows = []
        for field, m in found.items():
            if m["header"]:
                s = body.iloc[:, col_of[m["header"]]]
                if field == amount:
                    parsed = [parse_amount(v) for v in s]
                    out[field] = [x for x, _ in parsed]
                    bad_rows = [int(i) + 1 for (_, st), i in zip(parsed, body.index) if st == "bad"]
                elif field == key:
                    out[field] = [clean_key(v) for v in s]
                else:
                    out[field] = s
                status = "Matched" if m["rank"] == 0 else "Assumed"
                map_rows.append([label, field, status, m["header"],
                                 m["candidate"] if status == "Assumed" else "",
                                 "fallback candidate used - please confirm" if status == "Assumed" else ""])
            else:
                out[field] = None
                map_rows.append([label, field, "Missing", "", m["closest"] or "", "no candidate found - column left blank"])
        if bad_rows:
            notes.append(f"{label}: {len(bad_rows)} amount value(s) could not be read as numbers "
                         f"(sheet rows {', '.join(map(str, bad_rows[:8]))}{'...' if len(bad_rows) > 8 else ''}); left blank.")
        if keep_all:
            mapped = {m["header"] for m in found.values() if m["header"]}
            for h, i in col_of.items():
                if h not in mapped:
                    out[h if h not in out.columns else f"{h} (extra)"] = body.iloc[:, i]
        frames.append(out)
    if not used_any:
        raise UserError(f"'{p.name}': no sheet had the columns I was asked to find. "
                        "Run --inspect on it to see its headers, then tell me which ones to use.")
    return frames, map_rows, notes


def unit_hint(values):
    v = pd.Series(values).dropna().abs()
    v = v[v > 0]
    if v.empty:
        return None, "no values"
    med = float(v.median())
    nonint = float((v % 1 != 0).mean())
    if med >= 1000:
        hint = "looks like full units (dollars)"
    elif nonint > 0.5:
        hint = "small numbers with decimals - could be millions or thousands"
    else:
        hint = "unclear"
    return med, hint


# --------------------------------------------------------------------------- reconciliation
def reconcile(comb, ctl, key, amount, tol):
    if not math.isfinite(tol) or tol < 0:
        raise UserError("Use a finite, non-negative matching tolerance.")
    for side, frame in (("source", comb), ("control", ctl)):
        if frame is None:
            continue
        if frame.empty:
            raise UserError(f"Unable to verify: no rows in the {side}.")
        if amount and (frame[amount].isna().any() or not frame[amount].map(math.isfinite).all()):
            raise UserError(f"Unable to verify: missing or invalid {side} amount. Check the original rows.")
        if key and ctl is not None:
            keys = frame[key].astype("string").str.strip().str.upper()
            if keys.isna().any() or keys.eq("").any() or keys.duplicated().any():
                raise UserError(f"Unable to verify: missing or repeated {side} key. Provide one row per key.")
    res = {}
    src_rows = comb.groupby("Source").size()
    tot = comb.groupby("Source")[amount].sum(min_count=1).fillna(0.0) if amount else None
    res["sources"] = [(s, int(src_rows[s]), float(tot[s]) if amount else None) for s in src_rows.index]
    res["combined_total"] = float(sum(t for _, _, t in res["sources"])) if amount else None
    if ctl is None:
        res["detail"] = None
        return res
    res["control_total"] = float(ctl[amount].sum(skipna=True))
    res["control_rows"] = len(ctl)
    res["diff_total"] = res["combined_total"] - res["control_total"]
    if not key:
        res["detail"] = None
        return res

    def agg(df):
        d = df[df[key].notna()].copy()
        d["_k"] = d[key].astype(str).str.strip().str.upper()
        g = d.groupby("_k").agg(Key=(key, "first"), Source=("Source", lambda x: "; ".join(sorted(set(x)))),
                                Rows=(key, "size"), Amount=(amount, lambda x: x.sum(min_count=1)))
        return g, int((g["Rows"] > 1).sum())

    s, dup_s = agg(comb)
    c, dup_c = agg(ctl)
    m = s.join(c, how="outer", lsuffix="_src", rsuffix="_ctl")
    m["Key"] = m["Key_src"].fillna(m["Key_ctl"])
    m["Source"] = m["Source_src"].fillna("(control only)")
    sa, ca = m["Amount_src"].fillna(0.0), m["Amount_ctl"].fillna(0.0)
    m["Diff"] = sa - ca

    def status(r):
        if pd.isna(r["Rows_src"]):
            return "Only in control"
        if pd.isna(r["Rows_ctl"]):
            return "Only in source"
        return "Matched" if abs(r["Diff"]) <= tol + 1e-9 else "Amount differs"

    m["Status"] = m.apply(status, axis=1)
    res.update(detail=m, dup_src=dup_s, dup_ctl=dup_c,
               nokey_src=int(comb[key].isna().sum()), nokey_ctl=int(ctl[key].isna().sum()))
    return res


# --------------------------------------------------------------------------- output workbook
HDR_FILL = PatternFill("solid", fgColor="1F3864")
BAD_FILL = PatternFill("solid", fgColor="FDE9E7")
OK_FILL = PatternFill("solid", fgColor="E8F3EA")
THIN = Side(style="thin", color="999999")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
NUM = "#,##0.00;[Red]-#,##0.00"


def put_table(ws, r0, headers, rows, num_cols=(), int_cols=()):
    for j, h in enumerate(headers):
        c = ws.cell(r0, 1 + j, h)
        c.font, c.fill, c.border = Font(bold=True, color="FFFFFF"), HDR_FILL, BORDER
        c.alignment = Alignment(wrap_text=True, vertical="center")
    for i, row in enumerate(rows):
        for j, v in enumerate(row):
            c = ws.cell(r0 + 1 + i, 1 + j, clean_cell(v))
            c.border = BORDER
            if j in num_cols:
                c.number_format = NUM
            elif j in int_cols:
                c.number_format = "#,##0"
    return r0 + len(rows) + 2


def autofit(ws, cap=60):
    widths = {}
    for row in ws.iter_rows(min_row=1, max_row=min(ws.max_row, 500)):
        for c in row:
            if c.value is not None:
                widths[c.column_letter] = max(widths.get(c.column_letter, 8), min(len(str(c.value)) + 2, cap))
    for col, w in widths.items():
        ws.column_dimensions[col].width = w


def by_source_table(res, ctl_name):
    detail = res.get("detail")
    has_ctl = "control_total" in res
    headers = ["Source", "Rows", "Amount"] + (["Keys matched", "Amount differs", "Only in this file"] if detail is not None else [])
    rows = []
    counts = {}
    if detail is not None:
        for lab, g in detail.groupby("Source"):
            vc = g["Status"].value_counts()
            counts[lab] = [int(vc.get("Matched", 0)), int(vc.get("Amount differs", 0)),
                           int(vc.get("Only in source", 0)) + int(vc.get("Only in control", 0))]
    labels = [s for s, _, _ in res["sources"]]
    for s, n, t in res["sources"]:
        rows.append([s, n, t] + (counts.get(s, [0, 0, 0]) if detail is not None else []))
    for lab in counts:
        if lab not in labels and lab != "(control only)":
            rows.append([f"{lab} (key in more than one file)", None, None] + counts[lab])
    tm = sum(r[3] for r in rows) if detail is not None else 0
    td = sum(r[4] for r in rows) if detail is not None else 0
    ts = sum(r[5] for r in rows if not str(r[0]).startswith("(")) if detail is not None else 0
    rows.append(["All sources combined", sum(n for _, n, _ in res["sources"]), res["combined_total"]] +
                ([tm, td, ts] if detail is not None else []))
    if has_ctl:
        co = counts.get("(control only)", [0, 0, 0])[2] if detail is not None else 0
        rows.append([f"Control: {ctl_name}", res["control_rows"], res["control_total"]] + ([None, None, co] if detail is not None else []))
        rows.append(["Combined minus control", None, res["diff_total"]] + ([None, None, None] if detail is not None else []))
    return headers, rows


def conclusion(res, tol):
    if "control_total" not in res:
        return "Files combined. No control file was given, so nothing was reconciled."
    d = res["diff_total"]
    t = ("Totals agree within the tolerance" if abs(d) <= tol + 1e-9 else f"Totals differ by {money(d)}")
    det = res.get("detail")
    if det is None:
        return t + ". Row-level matching was not run (no key field)."
    vc = det["Status"].value_counts()
    n = int(len(det) - vc.get("Matched", 0))
    return f"{t}. {int(vc.get('Matched', 0))} keys matched, {n} break(s) to review."


def write_workbook(out_path, comb, res, map_rows, notes, units, args, ctl_name, key, amount):
    wb = Workbook()
    es = wb.active
    es.title = "Email Summary"
    today = dt.date.today().isoformat()
    es["A1"] = f"Reconciliation summary - {today}"
    es["A1"].font = Font(bold=True, size=14)
    es["A2"] = conclusion(res, args.tol)
    es["A2"].font = Font(bold=True)
    r = 4
    if amount:
        hdr, rows = by_source_table(res, ctl_name)
        r = put_table(es, r, hdr, rows, num_cols={2}, int_cols={1, 3, 4, 5})
        last = r - 2
        if "control_total" in res:
            for col in range(1, len(hdr) + 1):
                es.cell(last, col).font = Font(bold=True)
                es.cell(last, col).fill = OK_FILL if abs(res["diff_total"]) <= args.tol + 1e-9 else BAD_FILL
    es.cell(r, 1, f"Checked: totals by file{' against the control total' if 'control_total' in res else ''}"
                  f"{', and each key against the control file' if res.get('detail') is not None else ''}; tolerance {args.tol:g}. "
                  "Not checked: whether the source files or the control file are themselves right.").alignment = Alignment(wrap_text=False)
    autofit(es)

    cb = wb.create_sheet("Combined")
    cb.append([clean_cell(c) for c in comb.columns])
    for c in cb[1]:
        c.font, c.fill = Font(bold=True, color="FFFFFF"), HDR_FILL
    for row in comb.itertuples(index=False, name=None):
        cb.append([clean_cell(v) for v in row])
    if amount and amount in comb.columns:
        j = list(comb.columns).index(amount) + 1
        for rr in range(2, cb.max_row + 1):
            cb.cell(rr, j).number_format = NUM
    cb.freeze_panes = "A2"
    autofit(cb, 40)

    rc = wb.create_sheet("Reconciliation")
    rc["A1"] = "Reconciliation"
    rc["A1"].font = Font(bold=True, size=14)
    rc["A2"] = conclusion(res, args.tol)
    r = 4
    if amount:
        hdr, rows = by_source_table(res, ctl_name)
        r = put_table(rc, r, hdr, rows, num_cols={2}, int_cols={1, 3, 4, 5})
    det = res.get("detail")
    if det is not None:
        vc = det["Status"].value_counts()
        abs_diff = det.groupby("Status")["Diff"].apply(lambda x: float(x.abs().sum()))
        rows = [[s, int(vc.get(s, 0)), float(abs_diff.get(s, 0.0))] for s in
                ["Matched", "Amount differs", "Only in source", "Only in control"]]
        r = put_table(rc, r, ["Key status", "Keys", "Sum of absolute differences"], rows, num_cols={2}, int_cols={1})
    checks = []
    if det is not None:
        checks += [["Keys repeated within the source files", res["dup_src"]],
                   ["Keys repeated within the control file", res["dup_ctl"]],
                   ["Source rows with no key (listed in Breaks)", res["nokey_src"]],
                   ["Control rows with no key (listed in Breaks)", res["nokey_ctl"]]]
    if checks:
        r = put_table(rc, r, ["Check", "Count"], checks, int_cols={1})
    if units:
        r = put_table(rc, r, ["Unit check (report only, nothing converted)", "Typical size (median)", "Reading"],
                      [[n, m, h] for n, m, h in units], num_cols={1})
    autofit(rc)

    bk = wb.create_sheet("Breaks")
    brk = []
    if det is not None:
        d = det[det["Status"] != "Matched"].copy()
        d["_a"] = d["Diff"].abs()
        d = d.sort_values(["Status", "_a"], ascending=[True, False])
        for _, x in d.iterrows():
            brk.append([x["Status"], x["Key"], x["Source"],
                        None if pd.isna(x["Amount_src"]) else x["Amount_src"],
                        None if pd.isna(x["Amount_ctl"]) else x["Amount_ctl"], x["Diff"]])
        for tag, n in (("No key (source)", res["nokey_src"]), ("No key (control)", res["nokey_ctl"])):
            if n:
                brk.append([tag, "(blank)", "", None, None, None])
    put_table(bk, 1, ["Status", "Key", "Source", "Source amount", "Control amount", "Difference (source minus control)"],
              brk or [["No breaks found by these checks", "", "", None, None, None]], num_cols={3, 4, 5})
    bk.freeze_panes = "A2"
    autofit(bk)

    mp = wb.create_sheet("Mapping")
    put_table(mp, 1, ["File / sheet", "Field", "Result", "Header found", "Candidate used / closest header", "Note"], map_rows)
    mp.freeze_panes = "A2"
    autofit(mp)

    nt = wb.create_sheet("Notes")
    lines = [f"Run date: {today}", f"Tolerance for a match: {args.tol:g}",
             "Keys are compared ignoring capital letters and spaces at the ends; matching requires one row per key.",
             "Amounts: currency symbols and thousands commas removed; (123) read as negative; amounts that look "
             "ambiguous (for example 1.234,56) stop the run for review.",
             "Units are reported only. Nothing was converted."] + notes + [
             "What this does NOT show: that the source files or the control file are correct, that nothing is missing "
             "from both, or that a matching key means the same transaction. It only shows how these files agree on the key and amount."]
    for i, t in enumerate(lines, 1):
        nt.cell(i, 1, t)
    nt.column_dimensions["A"].width = 140

    tmp = str(out_path) + ".tmp"
    wb.save(tmp)
    os.replace(tmp, out_path)


# --------------------------------------------------------------------------- commands
def parse_sheet_rules(vals):
    out = []
    for v in vals or []:
        out += [x.strip() for x in v.split(",") if x.strip()]
    return out


def load_mapping(args):
    mapping, ctl_map = {}, {}
    if args.mapping:
        txt = args.mapping.strip()
        try:
            data = json.loads(txt if txt.startswith("{") else Path(args.mapping).read_text(encoding="utf-8-sig"))
        except FileNotFoundError:
            raise UserError(f"I can't find the mapping file '{args.mapping}'.")
        except json.JSONDecodeError as e:
            raise UserError(f"The mapping is not valid JSON ({e.msg} at line {e.lineno}).")
        for k, v in data.items():
            if k == "_control":
                ctl_map = {f: ([c] if isinstance(c, str) else list(c)) for f, c in v.items()}
            else:
                mapping[k] = [v] if isinstance(v, str) else list(v)
    for name in [x.strip() for x in (args.keep or "").split(",") if x.strip()]:
        mapping.setdefault(name, [name])
    for f in (args.key, args.amount):
        if f:
            mapping.setdefault(f, [f])
    if not mapping:
        raise UserError("Tell me which columns to keep: give --mapping (field -> candidate headers) or --keep \"Col A,Col B\".")
    return mapping, ctl_map


def cmd_inspect(files, sheet_rules):
    if not files:
        raise UserError("Give me at least one file to inspect.")
    for f in files:
        raw = load_raw(f, sheet_rules)
        for sheet, df in raw.items():
            name = Path(f).name + (f" / {sheet}" if sheet else "")
            pos = find_header(df)
            if pos is None:
                print(f"- {name}: no header row found in the first 10 rows ({len(df)} rows read).")
                continue
            hdrs = [h for h in unique_headers(df.iloc[pos].tolist()) if h]
            n = len(df) - pos - 1
            print(f"- {name}: header on row {pos + 1}, about {n} data rows, {len(hdrs)} columns")
            print("  headers: " + " | ".join(hdrs[:MAX_HEADERS_SHOWN]))
            if len(hdrs) > MAX_HEADERS_SHOWN:
                print(f"  (+{len(hdrs) - MAX_HEADERS_SHOWN} more columns not shown)")
            pers = [h for h in hdrs if PERSONAL_WORDS & set(re.findall(r"[a-z]+", h.lower()))]
            if pers:
                print("  possible personal-data columns (check before sharing): " + ", ".join(pers[:10]))


def run(args):
    sheet_rules = parse_sheet_rules(args.sheet)
    if args.inspect:
        return cmd_inspect(args.files, sheet_rules)
    if not args.files:
        raise UserError("Give me at least one file to combine.")
    mapping, ctl_map = load_mapping(args)
    key, amount = args.key, args.amount
    if args.control and not amount:
        raise UserError("To reconcile against a control file I need --amount (the field holding the money).")
    if key and key not in mapping or amount and amount not in mapping:
        raise UserError("--key and --amount must be field names from the mapping.")

    frames, map_rows, notes = [], [], []
    for f in args.files:
        fr, mr, nt = read_table(f, sheet_rules, mapping, key, amount, args.keep_all)
        frames += fr
        map_rows += mr
        notes += nt
    comb = pd.concat(frames, ignore_index=True)
    if len(comb) > MAX_EXCEL_ROWS:
        raise UserError(f"The combined table has {len(comb):,} rows, more than one Excel sheet can hold. Split the inputs.")

    ctl, ctl_name = None, ""
    if args.control:
        ctl_name = Path(args.control).name
        cmap = {f: ctl_map.get(f, mapping[f]) for f in (key, amount) if f}
        cf, cm, cn = read_table(args.control, [], cmap, key, amount, False, label_prefix="Control: ")
        map_rows += cm
        notes += cn
        ctl = pd.concat(cf, ignore_index=True)

    res = reconcile(comb, ctl, key, amount, args.tol)
    units = []
    if amount:
        for s in comb["Source"].unique():
            med, h = unit_hint(comb.loc[comb["Source"] == s, amount])
            units.append([s, med, h])
        if ctl is not None:
            med, h = unit_hint(ctl[amount])
            units.append([f"Control: {ctl_name}", med, h])
        meds = [u[1] for u in units if u[1]]
        if len(meds) > 1 and max(meds) / min(meds) >= 100:
            notes.append("UNIT WARNING: typical amounts differ by 100x or more between files. One may be in millions or "
                         "thousands and the other in full units. Nothing was converted; check before trusting the totals.")
    out = Path(args.out)
    write_workbook(out, comb, res, map_rows, notes, units, args, ctl_name, key, amount)

    # ---- plain-text report
    print(f"Combined {len(comb):,} rows from {len(res['sources'])} file/sheet(s). Output: {out.resolve()}")
    assumed = [m for m in map_rows if m[2] == "Assumed"]
    missing = [m for m in map_rows if m[2] == "Missing"]
    print(f"ASSUMED (fallback header used): {len(assumed)}")
    for m in assumed:
        print(f"  - {m[0]}: '{m[1]}' taken from '{m[3]}'")
    print(f"MISSING (no header found): {len(missing)}")
    for m in missing:
        print(f"  - {m[0]}: '{m[1]}' (closest header: {m[4] or 'none close'})")
    for n in notes:
        print("NOTE: " + n)
    print(conclusion(res, args.tol))
    if amount:
        hdr, rows = by_source_table(res, ctl_name)
        print("| " + " | ".join(hdr) + " |")
        print("|" + "---|" * len(hdr))
        for r in rows:
            print("| " + " | ".join("" if v is None else (money(v) if isinstance(v, float) else str(v)) for v in r) + " |")
    return res


# --------------------------------------------------------------------------- self test
def selftest():
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        good = pd.DataFrame({"Source": ["demo"], "ID": ["A"], "Amount": [0.0]})
        for invalid in (good.assign(Amount=float("nan")), good.assign(Amount=float("inf")),
                        good.assign(ID=None), good.assign(ID=" "),
                        pd.concat([good.assign(Amount=40), good.assign(ID=" a ", Amount=60)])):
            other = good.assign(Amount=100) if len(invalid) > 1 else good
            for src, control in ((invalid, other), (other, invalid)):
                try:
                    reconcile(src, control, "ID", "Amount", 0)
                except UserError as exc:
                    assert "Unable to verify" in str(exc)
                else:
                    raise AssertionError("Invalid input accepted")
        # North.xlsx: title row above the header, a Total row, a Summary sheet, a text amount
        wb = Workbook()
        ws = wb.active
        ws.title = "Jan"
        ws.append(["North region - January"])
        ws.append([])
        ws.append(["Policy ID", "Region", "Premium Amount", "Notes"])
        ws.append(["P001", "North", 1000, "x"])
        ws.append(["P002", "North", 250.5, "x"])
        ws.append(["P003", "North", "$1,200.50", "x"])
        ws.append(["Total", None, 2451.0, None])
        s2 = wb.create_sheet("Summary")
        s2.append(["Metric", "Value"])
        s2.append(["Rows", 3])
        wb.save(td / "North.xlsx")
        # South.csv: semicolon delimiter, renamed amount column, negative in brackets
        (td / "South.csv").write_text("Policy ID;Region;Prem Amt;Extra\nP004;South;500;a\nP005;South;(75.25);b\nP006;South;300;c\n", encoding="utf-8")
        # Control: P004 differs by 5, P006 missing
        (td / "GL.csv").write_text("Ref,GL Amount\nP001,1000.00\nP002,250.50\nP003,1200.50\nP004,505.00\nP005,-75.25\n", encoding="utf-8")
        mapping = {"Policy ID": ["Policy ID", "Policy No"], "Premium Amount": ["Premium Amount", "Prem Amt"],
                   "Region": ["Region"], "Cost Centre": ["Cost Centre"],
                   "_control": {"Policy ID": ["Ref"], "Premium Amount": ["GL Amount"]}}
        (td / "map.json").write_text(json.dumps(mapping), encoding="utf-8")
        out = td / "result.xlsx"

        def go(argv):
            return run(build_parser().parse_args(argv))

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            res = go([str(td / "North.xlsx"), str(td / "South.csv"), "--mapping", str(td / "map.json"), "--key", "Policy ID",
                      "--amount", "Premium Amount", "--control", str(td / "GL.csv"), "--out", str(out)])
        text = buf.getvalue()
        print(text)
        det = res["detail"]
        vc = det["Status"].value_counts().to_dict()
        assert vc == {"Matched": 4, "Amount differs": 1, "Only in source": 1}, vc
        assert abs(res["combined_total"] - 3175.75) < 1e-9 and abs(res["control_total"] - 2880.75) < 1e-9
        assert abs(res["diff_total"] - 295.0) < 1e-9
        assert "'Premium Amount' taken from 'Prem Amt'" in text, "assumed not reported"
        assert "'Cost Centre' (closest header" in text, "missing not reported"
        assert "removed 1 total row" in text and "Skipped North.xlsx / Summary" in text
        wb2 = load_workbook(out)
        assert wb2.sheetnames == ["Email Summary", "Combined", "Reconciliation", "Breaks", "Mapping", "Notes"], wb2.sheetnames
        assert wb2["Combined"].max_row == 7, wb2["Combined"].max_row  # header + 6 rows
        assert [c.value for c in wb2["Combined"][1]][:2] == ["Source", "Source row"]
        assert "Notes" not in [c.value for c in wb2["Combined"][1]] and "Extra" not in [c.value for c in wb2["Combined"][1]]
        assert wb2["Breaks"].max_row == 3, wb2["Breaks"].max_row  # header + 2 breaks
        assert "Totals differ by 295.00" in wb2["Email Summary"]["A2"].value

        # --keep and no control: consolidate only
        out2 = td / "plain.xlsx"
        with contextlib.redirect_stdout(io.StringIO()):
            go([str(td / "South.csv"), "--keep", "Policy ID,Prem Amt", "--out", str(out2)])
        assert out2.exists() and [c.value for c in load_workbook(out2)["Combined"][1]] == ["Source", "Source row", "Policy ID", "Prem Amt"]

        # --inspect caps headers at 40
        (td / "wide.csv").write_text(",".join(f"Col{i}" for i in range(60)) + "\n" + ",".join("1" for _ in range(60)) + "\n", encoding="utf-8")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            go(["--inspect", str(td / "wide.csv")])
        assert "(+20 more columns not shown)" in buf.getvalue() and "Col40" not in buf.getvalue()

        # amount parsing
        assert parse_amount("(1,234.50)") == (-1234.5, "ok") and parse_amount("$ 1,200.50")[0] == 1200.5
        assert parse_amount("1.234,56")[1] == "bad" and parse_amount("n/a")[1] == "bad" and parse_amount(None)[1] == "empty"

        # failures: no workbook may be written
        (td / "bad.xlsx").write_bytes(b"not an excel file")
        for argv, frag in [([str(td / "bad.xlsx"), "--keep", "A"], "couldn't open"),
                           ([str(td / "missing.csv"), "--keep", "A"], "can't find"),
                           ([str(td / "South.csv"), "--keep", "Nothing Like This"], "no sheet had the columns"),
                           ([str(td / "South.csv"), "--mapping", json.dumps({"Policy ID": ["Policy ID"], "Z": ["Z"]}),
                             "--key", "Policy ID", "--amount", "Z"], "required column")]:
            o = td / "never.xlsx"
            try:
                go(argv + ["--out", str(o)])
            except UserError as e:
                assert frag in str(e), (frag, str(e))
                assert not o.exists()
            else:
                raise AssertionError(f"expected failure containing {frag!r}")
    print("SELFTEST PASSED")


def build_parser():
    p = argparse.ArgumentParser(description="Combine Excel/CSV files and reconcile them against a control file.")
    p.add_argument("files", nargs="*", help="xlsx / xlsm / xls / csv files to combine")
    p.add_argument("--inspect", action="store_true", help="list detected headers per file (max 40) and exit")
    p.add_argument("--mapping", help="mapping JSON file or inline JSON: field -> ordered candidate headers")
    p.add_argument("--keep", help="comma-separated column names to keep (each is its own field)")
    p.add_argument("--keep-all", action="store_true", help="also keep columns that are not mapped")
    p.add_argument("--key", help="field that identifies a row (for row-level matching)")
    p.add_argument("--amount", help="field holding the money")
    p.add_argument("--control", help="control file (for example a GL extract) to reconcile against")
    p.add_argument("--tol", type=float, default=0.01, help="largest difference still counted as a match (default 0.01)")
    p.add_argument("--sheet", action="append", help="sheet names to read, comma separated; prefix with ! to exclude")
    p.add_argument("--out", default="consolidated_reconciliation.xlsx", help="output workbook path")
    p.add_argument("--selftest", action="store_true")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.selftest:
        return selftest()
    try:
        run(args)
    except UserError as e:
        sys.exit(f"ERROR: {e}")


if __name__ == "__main__":
    main()
