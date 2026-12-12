# Skill set and tools for the co-creation program — build plan

Goal: lower the technical barrier so ops users can *use* Power Platform when they need it, not just attend
training. Constraint: users have M365 E5 + Copilot (Premium) only; no agentic Power Automate (the designer
Copilot was retired 30 Nov 2026 and its replacement needs GitHub Copilot CLI / Claude Code), no Cowork, no
Azure AI, no code apps. Facts checked on Microsoft Learn 2026-12-12.

Principle: **accuracy comes from real, working artefacts; AI is the way people reach them.** A step guide
written from a flow that has actually run beats one an AI imagines.

---

## 1. What we build

### Skills (Copilot Chat personal skills; copies also go into the coach agent, max 8 per agent)

| # | Skill | Job | Main sources | Status |
|---|---|---|---|---|
| 1 | `ops-case-intake` | Frame a case → one-page Case Card; fit and licence check | pp-skill-system `material-gap-analysis` + `requirement-interview` lenses | **Built**, 3 simulated runs |
| 2 | `flow-to-guide` | A working flow export (.zip or definition.json) → a step-by-step **build guide** in Word: every trigger/action in build order, what to search for in the designer, each field's value, dynamic content names, expressions, settings (concurrency, run after, pagination), guardrails, and screenshot checkpoints | Fork of PnP `power-automate-documentation-and-training` (MIT): its export walker, card "how to configure" rows and guardrail catalogue; output changed from animated HTML to a guide; adds a Python walker script so step order and counts are exact | **Built** 2026-12-12 (`skills/flow-to-guide`, upload `dist/flow-to-guide.zip`); script self-test + 3 input types; 2 simulated runs on real flows |
| 3 | `flow-guide` | A user's requirement → a guided build, **recipe first**: match the nearest verified recipe and adapt it; generate steps only where no recipe fits, labelled "unverified" and cited to Microsoft Learn; gives 3–4 steps at a time, then "send me a screenshot" and checks it before continuing | Recipe library (§3), `pa-behaviour.md` reference, PnP guardrail patterns | **Built** 2026-12-12 (`dist/skills/flow-guide.zip`); proxy-tested, see `tests/agent-proxy/RESULTS.md` |
| 4 | `flow-fix` | Error message or run-history screenshot → likely cause → fix steps, using a known-errors file before guessing | `known-errors.md` (grows from program tickets), flow checker / run history | **Built** 2026-12-12 (`dist/skills/flow-fix.zip`); proxy-tested, see `tests/agent-proxy/RESULTS.md` |
| 5 | `skill-coach` | Case Card → `SKILL.md` draft (name, trigger-rich description, numbered steps, output format, limits) → score against Cowork's four areas (trigger clarity, instruction detail, scope, robustness) → test pack (3 should-trigger, 2 should-not, 1 missing-input) → revise from the results the user pastes back | MS Chat-skill design rules + test checklist; Cowork rubric; pp-skill-system `cs-skill-design.md` (procedural vs analytical, examples-as-evidence) | **Built** 2026-12-12 (`dist/skills/skill-coach.zip`); proxy-tested, see `tests/agent-proxy/RESULTS.md` |
| 6 | `pp-advisor` | "Should I use X or Y?" — recommends the simplest adequate option, names the condition that would justify the richer one, pushes back on unneeded complexity, applies the licence list | pp-skill-system triage judgement rules (lightweight-analysis, use-case archetypes) rewritten for business users | **Built** 2026-12-12 (`dist/skills/pp-advisor.zip`); proxy-tested, see `tests/agent-proxy/RESULTS.md` |
| 7 | `excel-consolidate-reconcile` | Pattern skill for Track C: combine N workbooks, map headers by meaning, reconcile to control totals, list breaks; points to Power Query for monthly refreshable versions | pp-skill-system Agent Builder notes (input reader, header mapping, select-by-period) | **Built** 2026-12-12 (`dist/skills/excel-consolidate-reconcile.zip`); script self-test + proxy run on masked CSVs |
| — | PnP `power-automate-documentation-and-training` | Used **as is** by the program team in Copilot in SharePoint to make click-through training pages for each recipe | PnP | Adopt; test in tenant |

### Shared reference files (bundled into skills 2–4 and the coach agent's knowledge)

- `pa-behaviour.md` — rules that make guides correct (see §4).
- `known-errors.md` — error text → cause → fix, grown from real program cases.
- `licence-list.md` — standard set vs the three paid items (same as the intake skill).

### Non-AI tools (the most reliable ones)

| Tool | What it gives users | Notes |
|---|---|---|
| **Recipe library** (SharePoint) | For each common pattern: a tested reference flow, its build guide (from `flow-to-guide`), a training page (PnP), screenshots | The core asset; §3 |
| **Send a copy** | User gets an email and creates their own copy of a working flow with their own connections | Documented feature; sender needs one successful run since the last edit; design flows to use "Get my profile" etc. instead of hard-coded people |
| **Import Package (Legacy)** | User imports a recipe .zip, then picks their connections | Needs Environment Maker role and third-party cookies; **blocked if admin turned on "Create in Dataverse solutions" by default** — check with IT |
| Built-in templates | Start points for common patterns | Quality varies; recipes preferred |
| Flow checker + run history | Built-in troubleshooting | Taught in the troubleshooting lesson; feeds `flow-fix` |

### The coach agent (Agent Builder, shared in Teams)

Instructions: role, tone, "recipe first, screenshot checkpoints, cite or label unverified".
Knowledge: recipe library folder, teaching materials, `pa-behaviour.md`, `known-errors.md`; websites
(max 4, ≤2 path levels): learn.microsoft.com/power-automate, /sharepoint, /power-apps, /power-query.
Skills (8): intake, flow-guide, flow-fix, flow-to-guide, skill-coach, pp-advisor, excel-consolidate-reconcile,
one spare. Feedback: a "Report a wrong answer" Forms link in the instructions → SharePoint list → weekly
review → update recipes / known-errors (this is what keeps it "living").

---

## 2. The PnP skill: what it captures and what it doesn't

**What it does.** It reads a cloud-flow export (legacy package, solution .zip or `definition.json`), plays the
flow back to the user step by step for correction, masks real values, asks only for the "why" it can't infer,
and fills a fixed HTML template that lets a learner click through the flow in SharePoint. It is built for
Copilot in SharePoint. MIT licence.

**What it captures that we need** (this is the reusable "Power Automate behaviour"):
1. **How to read a flow definition correctly**: take the trigger first, order siblings by `runAfter`, recurse
   into every container (`Foreach` → `actions`; `Until` → `actions` + exit `expression` + `limit`; `If` →
   `actions` / `else.actions`; `Switch` → `cases.*` / `default`; `Scope`), and count the steps out loud. It
   also says where settings live: concurrency in `runtimeConfiguration`, `splitOn` and `recurrence` on the
   trigger, connector and operation in `inputs.host`, expressions as strings starting with `@`.
2. **A step-card format in the designer's own words**: what / why / **how to configure** as label–value rows,
   with the dynamic content name in bold and the expression in backticks, e.g. `Trigger **Feed title**
   (`body/title`)`. That is exactly the shape of a good step-by-step guide.
3. **A guardrail catalogue** of 12 settings that cause real failures: polling duplicates, Split On, missing
   lookup before create, empty condition arms, Do until without a limit, Do until reading the HTTP status,
   Apply to each concurrency racing on variables, run-after error paths, parallel branches, hard-coded IDs,
   HTML into plain-text columns, unsecured inputs/outputs.
4. **Discipline**: never invent, merge or drop a step; confirm the playback before generating; mask real
   values; don't claim test evidence that wasn't given.

**What it doesn't capture:**
- It only works **from an existing flow**. It has nothing for building a *new* flow from a requirement.
- No designer navigation (where to click, which search term finds which action, how to create a connection).
- No knowledge of connector parameters beyond what the export shows, and no expression-writing help.
- Its output is an animated HTML lesson, not a printable build guide.

**Verdict.** Converting it **as is** won't make an agent give accurate guides for new flows. But its core —
the export walker, the how-to-configure card and the guardrail catalogue — is exactly what makes a guide
accurate **when the guide is generated from a real flow**. So we fork it into `flow-to-guide` (export →
build guide) and use that to manufacture the recipe library. `flow-guide` then serves new requests from those
recipes. Accuracy comes from the export; the AI only explains and adapts.

---

## 3. Recipe library: how accurate guides get made

For each common pattern (start with ~10: reminder before a date, weekly digest of overdue items, Forms
response → list item, simple approval, document review cycle, new file → notify owner, list item change →
email, scheduled Excel/Online table → list, Teams message from list, monthly file collection reminder):

1. **Build the reference flow** in a dev environment. You can use Claude Code with the Power Automate plugin
   (you have it; users don't) to build and test-run it fast. Standard connectors only.
2. **Run it successfully** at least once (also required before "Send a copy").
3. **Export** the package (.zip).
4. **Run `flow-to-guide`** on the export → build guide (Word) with screenshot checkpoints. Review it by
   following it yourself in a clean flow once. Fix the guide, not the flow, where they disagree.
5. **Run the PnP skill** → click-through training page.
6. **Publish** to the library: guide, package, training page, "Send a copy" link, owner, version, date.
7. **Re-check quarterly** or when Microsoft changes the designer; failed steps reported by users go to
   `known-errors.md` or trigger a guide update.

Every program working session that builds a new pattern adds a recipe this way, so the library grows from
real cases.

---

## 4. `pa-behaviour.md` — rules a guide must respect

Topics to write (each rule checked against Microsoft Learn before it goes in, with the link):
- Variables: where Initialize variable may sit; set vs append; variables inside parallel Apply to each.
- Arrays: choosing array dynamic content inserts Apply to each automatically; when to use Filter array /
  Select instead.
- SharePoint Get items: default row count, Top Count, pagination setting, Filter Query uses internal column
  names (and how to find them), date filters.
- Dates and time zones: utcNow, addDays, formatDateTime, convertTimeZone; date-only columns.
- Triggers: polling vs instant, trigger conditions, duplicate runs on edit, Split On.
- Conditions: comparing empty/null values, string vs number.
- Error handling: Configure run after, Scope as try/catch, notify on failure.
- Teams and Outlook: post as Flow bot vs user, adaptive cards basics, shared mailbox actions.
- Approvals: who needs which licence (approvers don't), timeouts, reassignment.
- Ownership: co-owners, run-only users, connections tied to the creator, what happens when the owner leaves.
- Limits: run duration, Apply to each limits, throttling — link the Learn limits page rather than copy numbers.

---

## 5. Build process (same for every skill)

| Step | What | Proof needed to move on |
|---|---|---|
| 1. Source | Collect the method: pp-skill-system piece, PnP piece, MS Learn rules, 2–3 real examples | Sources listed in the skill header comment |
| 2. Draft | Author `SKILL.md` (+ references/scripts) here in Claude Code; reuse, don't rewrite, copied pieces | File under 20,000 chars; name/description valid (script check) |
| 3. Simulated runs | 2–3 persona dry runs with a pass/fail checklist (as done for intake); fix ambiguities they find | All checks pass on the last run |
| 4. Tenant pilot | Upload in Manulife Copilot Chat; run Microsoft's test list: explicit select, auto-select on and off, missing input, unclear request; then 3 real cases with friendly users | Works in tenant; no wrong-skill triggering |
| 5. Release | Master copy in the skill library with owner, version, date, change note; copy into the coach agent | Library entry complete |
| 6. Learn | Feedback list reviewed weekly; fixes go into recipes / known-errors first, skill text second | Change note per update |

Scripts (only `flow-to-guide` needs one): Python using only preinstalled packages; must handle a missing or
wrong file by saying so, never by returning a partial guide.

---

## 6. Build order (fits Month 0 + Month 1)

1. `flow-to-guide` + first 3 recipes (reminder, digest, Forms → list) — proves the accuracy chain end to end.
2. `flow-guide` + `pa-behaviour.md` (needs recipes to point at).
3. Coach agent v1 (intake, flow-guide, flow-to-guide, pp-advisor) + feedback form.
4. `skill-coach` (needed when Track C cases start, Month 2).
5. `flow-fix` + `known-errors.md` seeded from the first working sessions.
6. `excel-consolidate-reconcile` (demo asset; needed for the kick-off demo).
7. Remaining recipes from the case backlog.

## 7. Check with IT before relying on it

- Information Barriers: if on, Copilot Chat skills don't work at all → everything moves into admin-deployed
  agents.
- "Create in Dataverse solutions" default setting: if on, Import Package (Legacy) is blocked → use Send a copy.
- Environment Maker role in the default environment for participants.
- Web search allowed for Copilot (needed for Learn citations and agent website knowledge).
- Copilot in SharePoint can save HTML files to a library (PnP training pages).
