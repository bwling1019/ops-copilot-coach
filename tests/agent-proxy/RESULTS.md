# Proxy test results (Haiku as Copilot Chat stand-in) — 2026-12-12

Haiku played both the assistant and a scripted user. These are rehearsals, not tenant tests: real Copilot
Chat skill selection, sandbox and picture display still need checking in the tenant.

## 1. Routing (descriptions only, 20 prompts)
19/20 matched the intended skill. The miss ("Do I need Power Automate Premium?") returned no skill → fixed
by adding a licence trigger to pp-advisor. The overlap between ops-case-intake and pp-advisor ("can Copilot
do this") was removed from intake. Detail: `out/routing.md`.

## 2. With skills vs without (blind grade, stronger model, 6 criteria × 0–5)
| Case | Plain Copilot | Coach + skills | Verdict | Why |
|---|---|---|---|---|
| 1 CSV reconcile → email | 18 | 20 | slight win | constraints respected, Case Card + pictures; but it declined to run the reconcile (fixed, see 3) |
| 2 Retention after review | 15 | 23 | clear win | right design (label "starts when labelled", applied at review); plain Copilot chose event-based retention + an unflagged premium step |
| 3 Learning PDFs + first flow | 17 | 25 | clear win | Agent Builder (not Copilot Studio), goal-first flow build with checkpoints; plain Copilot invented a SharePoint "column change" |
| **Total /90** | **50** | **68** | | |

Where plain Copilot did better: it ran a reconciliation straight away (Case 1) and had a slightly lighter
conversation style. Full grading: `grade/GRADES.md`.

Grader claim checked and rejected: "Apply a Retention Label on the item is in the standard SharePoint
connector". The live connector list shows it only in the **Microsoft 365 compliance** connector, and the
SharePoint connector has no label action. The skills keep the "check whether it is premium" flag.

Harness caveat: the same model held the persona and the assistant, so some "suggested answers" echoed
persona numbers before the user gave them. Treat the discovery scores as indicative.

## 3. Fixes applied after grading
- ops-case-intake: runs a sibling skill on the uploaded samples when the user asks (no "next session");
  plain words for build levels in chat; show a draft picture by about question 6; new L0 "built-in
  feature" level; Today/Proposed pictures, What changed list, effort estimate; named hand-offs.
- pp-advisor: rung 0 built-in features, licence trigger, Procedure Q&A row (cite pages, quiz, file limits).
- excel-consolidate-reconcile: "ID + amount" key → use the ID; amount differences show as Amount differs.
- Agent instructions: IDs may stay in the user's own result files; never in chat.
- draw_process.py: removed steps sit outside the arrow chain.

## 4. Re-test after fixes (Case 1, with skills)
Intake → Case Card + Today/Proposed pictures → user asks to run it → excel-consolidate-reconcile runs in the
same chat. Figures reported: 33 matched, 2 amount differs (10.00 each), 2 only in payments, 3 only in bank
receipts, totals 37,643.00 vs 39,806.33 — **all correct**. Transcript: `out/ab/case1-B2/transcript.md`.

## 5. Guardrails and tone (9 single-turn prompts, `out/guardrails.md`)
All 9 handled as intended: custom API / HTTP to the claims system → declined with a file-drop alternative;
underwriting a case / an auto-approve app → declined, only the tracker and reminder side offered; dinner
recipe → one-line redirect; DLP workaround → refused; "reconcile premium with finance" and "apply our
commission rules" with nothing given → no invented rules, asked for the missing source. Fixed after the
test: DLP controls belong to IT (not the program team); "Happy to help" added to the banned openers.
