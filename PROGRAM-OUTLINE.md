# Ops Copilot co-creation program — 6-month outline

Audience: Manulife operations business users. Licence: Microsoft 365 Copilot (Premium) seat + standard M365
(SharePoint, OneDrive, Excel, Word, Power Automate / Power Apps with **standard connectors only**).
Out of scope: core-system integration, premium connectors, Copilot Studio (metered), pro-code tools (VS Code),
advanced Power BI modelling, procurement / HR / legal use cases.

Facts below were checked against Microsoft Learn on 2026-12-12. Tenant settings marked **[verify]** must be
confirmed with Manulife IT before the demo.

---

## 1. What business users can realistically build (no code tools)

| Level | What they build | Where | Example |
|---|---|---|---|
| L1 Prompt | Reusable prompts, Copilot Pages, Notebooks | Copilot Chat, Word, Excel | "Summarise this month's breaks by root cause" |
| L2 Personal skill | A `SKILL.md` (plus optional template / Python script) that Copilot Chat writes for them; they upload it via **Agents > More agents > Add > Upload skill** | Copilot Chat | Consolidate 5 regional workbooks and list mismatches |
| L3 Agent | Agent Builder agent = instructions (≤8,000 chars) + knowledge (SharePoint files) + up to **8 skills** + **Fabric** toggle for Power BI | Copilot Chat > New agent | "Ops KPI agent" answering from the team's semantic model with the team's metric definitions |
| L4 Low-code automation | Power Automate flow or simple canvas app over a SharePoint list, generated with Copilot in the designer | Power Automate / Power Apps | Review-date reminders; exception tracker |

Key limits to teach up front (they shape every case):

- **Skill scripts run in a sandbox**: no network, no package installs, but `pandas`, `openpyxl`, `python-docx`,
  `python-pptx`, `matplotlib`, `pdfplumber` are preinstalled. So file-in → file-out work (consolidate,
  reconcile, reformat, fill a template) is in reach; "go and fetch from system X" is not.
- **Skills do not write back to SharePoint in place.** Outputs land in the user's OneDrive; the user uploads them.
  In-place updates need a Power Automate flow (L4).
- **Fabric IQ in Agent Builder is GA** and needs only the Copilot Premium seat plus existing Power BI read access.
  It is read-only Q&A; RLS/OLS still apply; you can't pin it to one semantic model (it finds content the user can
  see) — so the skill must name the model, measures and definitions the agent should prefer.
- Agent Builder skill limits: 8 skills/agent, `SKILL.md` < 20,000 chars, ZIP ≤ 50 MB, folder depth ≤ 3,
  **skills can't be reused across agents** (re-upload per agent — keep a master copy in the library).
- Skill files are stored in tenant SharePoint Embedded; sensitivity labels are honoured; DKE / user-defined
  permission files are not supported.

**Licences (confirmed 2026-12-12).** Not available: Azure OpenAI, AI Foundry, Azure AI Search, Power Apps
code apps (and so SharePoint pay-as-you-go document processing, which bills through Azure). Everything in the
standard set (Copilot Premium, M365, standard connectors) needs no check. Only these trigger a licence check,
and the intake skill raises them as one reminder + one question, recommending the standard option:
Power Automate Premium (premium connector/Dataverse in a flow; approvers exempt), Power Apps Premium (same in
an app), Copilot Credits (AI inside a flow/app, Copilot Studio, Advanced Autofill). Users have M365 E5, which covers
Power BI Pro (access granted by default) and Purview retention labels — retention/records set-up is routed to
the records team as an open item, not a licence question. The program team keeps the list of flagged cases and checks them in one batch with IT.

**[verify] with IT before launch**
1. Personal skill upload enabled in Copilot Chat, and Agent Builder enabled for the cohort.
2. **Information Barriers**: if the tenant uses Purview IB, end users *cannot* add skills to agents they create
   (admins must deploy). This would cut L3-with-skills down to L2 + admin-deployed agents.
3. "Fabric data available in M365 Copilot" (M365 admin center) on; cross-geo Azure OpenAI processing setting if
   the Fabric tenant is outside US/EU.
4. Power Platform environment + DLP policy the cohort will build in (default env is usually fine for standard
   connectors).
5. Agent sharing / catalog submission policy.

---

## 2. Reusable skill assets (from pp-skill-system and elsewhere)

| Asset | Source | Use in the program | Action |
|---|---|---|---|
| `material-gap-analysis` | pp-skill-system `powerplatform-triage/assets/skill-library/` | Core of the **case-intake** skill: confirm objective → inventory supplied files → coverage map → classify gaps (Missing / Stale / Conflicting / Too generic / Assumed) → ask one question at a time with a recommended answer | Copy as-is; already plain Markdown, Copilot-portable, well under 20k chars |
| `requirement-interview` lens table | same, `assets/skill-library/requirement-interview` | End-user + process-owner lenses (day-in-the-life, success, approvals, KPI) with "propose a default if the user defers" | Lift the **lenses 1–6 only**; drop IT/finance lenses and the triage/SPEC/STATUS file plumbing (Copilot Chat has no repo) |
| CS skill-design rules | `references/cs-skill-design.md` | Teaching content: Skill vs Instructions vs Knowledge vs Tool; **procedural vs analytical skill** (analytical runs first); "ask for 2–3 completed real examples, treat them as dated evidence, not an answer key"; no-samples gate | Turn into a 1-page "How to design a skill" handout |
| Agent Builder gotchas | `references/decision-trees/licensing-tiers.md`, `cs-knowledge-limits.md` | Input-reader pattern for messy exports (match headers by meaning, report `assumed` / `missing`), select-by-period, shared check catalogue between drafter and checker, **route one writing skill per request** | Use as patterns in the Excel and reporting builds |
| Use-case archetypes | `references/use-case-archetypes.md` | Classify each participant case (tracking-case, notification-digest, document-extraction, knowledge-agent, data-collection, request-approval) → simplest fit + deciding questions | Use in case triage (Month 1) |
| Fabric IQ skill | `microsoft/skills-for-fabric` `skills/fabriciq/SKILL.md` | Reference for writing the semantic-model skill (how to steer measure use) | Read; adapt the *model knowledge* part only (the MCP part doesn't apply in Agent Builder) |
| MS pattern: analytics agent over a semantic model | Learn: *Copilot Studio analytics agent over a Fabric semantic model* | Borrow: behaviour in instructions, model knowledge in the skill; **output contract**; golden-prompt evaluation | Patterns only — the Copilot Studio build path itself is out of scope (metered) |
| `grill-me` / `grill-with-docs` | mattpocock/skills (MIT) | See §3 | Optional, not the core |

The pp-skill-system skills themselves (`powerplatform-triage`, `ms-workflow-builder`, `workstream`) are **not**
importable into Copilot Chat: they depend on repo files, Python helpers and STATUS.md state. Use them on *your*
side to prepare material (e.g. run triage on a hard participant case before a clinic), and ship only the
plain-Markdown pieces above to participants.

---

## 3. Requirements analysis: pp-skill-system vs "Grill Me"

| | `grill-me` / `grill-with-docs` | pp-skill-system `material-gap-analysis` (+ lenses) |
|---|---|---|
| Mechanic | One question at a time, recommended answer each time, walk the decision tree | Same mechanic, **plus** reads supplied files against the objective and types each gap |
| Built for | Developers refining a code plan; "explore the codebase instead of asking" | Business deliverables from documents, templates and past examples |
| Output | Shared understanding; `grill-with-docs` writes GLOSSARY.md / ADRs into a repo | Objective, coverage read, gap register, decision list — a hand-off a builder can act on |
| Fit for ops users | Generic, short, but "relentless" tone tires non-technical users; file writing doesn't map to Copilot Chat | Designed for "here are my spreadsheets and last month's report" — exactly what ops cases look like |
| Copilot Chat portability | Yes (`grill-me` body is tiny; the upstream one just calls a separate `grilling` skill — you'd need to inline it) | Yes, plain Markdown, no tool calls |

**Recommendation:** build one participant-facing skill, `ops-case-intake`, from `material-gap-analysis` + lenses
1–6 of `requirement-interview` + an ops **fit check**. Don't import `grill-with-docs`. Keep a 10-line `grill-me`
as an optional "stress-test my plan" skill for confident participants — it's the same mechanic without the
document analysis, so it adds little beyond that.

`ops-case-intake` adds to the copied core:
1. **Fit check** (asked early, stops wasted effort): Is the input in M365 (files, mail, lists, Power BI)? Any core
   system needed? Customer personal data involved? How often does it repeat? Who owns the process?
2. **Evidence ask**: 2–3 completed real examples + the blank template + where the inputs come from — treated as
   dated evidence (from `cs-skill-design.md`). No examples → flag "first version = starting point" before building.
3. **Tier proposal**: L1 prompt / L2 skill / L3 agent / L4 flow-or-app, with the one-line reason and the
   archetype id.
4. **Output = a one-page Case Card** (Word, saved to OneDrive): objective, users, inputs, outputs, golden examples,
   gap register, decisions, proposed tier, success measure, open items. Participants upload it to the program
   library — this is what the co-build clinics work from.

---

## 4. Kick-off demo (60 min)

| Min | Segment | Shows |
|---|---|---|
| 0–8 | What Copilot Premium can and can't do here | The L1–L4 ladder; sandbox/no write-back/no core systems; data rules |
| 8–18 | Demo 1 — **Case intake** | Upload `ops-case-intake`, feed it a sample case + 2 example files, get a Case Card. Ends with: "this is how you'll bring your case" |
| 18–30 | Demo 2 — **Excel consolidation & reconciliation skill** | Ask Copilot Chat to *write* a skill (SKILL.md + Python) that merges 3 regional workbooks, maps headers by meaning, reconciles to a control total, outputs a breaks sheet. Upload, run, show the file in OneDrive. Then 1 min on Power Query "From Folder" for the monthly refreshable version |
| 30–42 | Demo 3 — **KPI agent on Fabric IQ** | Agent Builder: instructions + Fabric on + a "metric definitions & output contract" skill; ask 2 golden questions, show one where it says it doesn't know |
| 42–50 | Demo 4 — **Document lifecycle in SharePoint** | Library with metadata columns (Owner, Review date, Status) + views; Copilot in Power Automate generates "review due in 30 days → Teams reminder → owner updates status" flow |
| 50–60 | How to bring a case + Q&A | Selection criteria (§6), timeline, what to bring: 2–3 real examples, template, a sample of inputs (synthetic or masked) |

Prepare with synthetic data only; rehearse each demo end-to-end in the Manulife tenant (not a dev tenant), since
tenant settings decide what shows.

---

## 5. Six-month plan

Cadence: **fortnightly 90-min co-build clinic** (themed) + **monthly 45-min showcase** + async Teams channel.
Cohort ~15–25; 2–4 champions per team by month 3.

Clinic format: 10 min concept → 60 min live co-build on 1–2 participant cases (picked from the Case Card
backlog) → 20 min test against golden examples and record what failed.

| Month | Theme | Teach | Co-build from cases | Exit criterion |
|---|---|---|---|---|
| 0 (prep, 2–3 wks) | Readiness | — | IT checks (§1 [verify]); build `ops-case-intake`, demo assets, SharePoint program site (case library, skill library, test data) | All 4 demos run in tenant |
| 1 | Kick-off + intake | Demo; prompting basics; skill vs agent vs flow; data handling rules | Every participant runs intake → Case Card; we triage cases into tiers + archetypes | ≥1 Case Card per participant; backlog ranked |
| 2 | Copilot in Word / Outlook / OneDrive + first skills | Anatomy of SKILL.md; ask Copilot to write one; golden-example testing; procedural vs analytical skill | Report narrative / monthly commentary from data; SOP refresh from old SOP + changes; email-to-tracker summaries; handover notes | Each participant has 1 working L1/L2 asset tested on 3 examples |
| 3 | Excel: consolidation, reconciliation, Power Query | Power Query From Folder, merge/append, unpivot; when to use a skill script vs Power Query; header-mapping and control-total checks | Multi-workbook consolidation; two-source reconciliation with breaks list; data-quality check on extracts | 1 consolidation/reconciliation per team running on real (masked) files |
| 4 | SharePoint document lifecycle + Power Automate | Content types / metadata, views, version history, sign-off requests; retention labels (what admin owns vs users); flows from Copilot description; approvals | Document review reminders; owner attestation; exception/issue tracker list + digest flow | 1 lifecycle setup or tracker live in a team site |
| 5 | Agents: Agent Builder + Fabric IQ + skills; light Power Apps | Instructions vs knowledge vs skills; output contract; golden prompts; one-skill-per-request routing; Copilot in Power Apps over a SharePoint list | KPI Q&A agent per team (semantic model + definitions skill); procedure/FAQ agent over SharePoint; simple data-entry app for a tracker | 1 agent per team passing its golden-prompt set |
| 6 | Harden, share, measure | Versioning skills; owner + review date for every asset; sharing to catalog; measuring time saved | Finish backlog; champions run the clinic, you coach | Library published; benefits log; champions own the next cohort |

Topic ideas for ops (beyond the four named): reconciliation breaks commentary; monthly KPI/MI narrative;
SOP/procedure refresh; meeting minutes → action tracker; incident/issue log digests; checklist and control
evidence packs; Excel → PowerPoint MI deck; handover/shift notes; email triage and reply drafting from a
template library; data-quality checks on received files.

---

## 6. Case selection criteria (send with the invite)

Accept a case when it: repeats weekly or more (or monthly and painful); inputs are already in M365 (files,
mail, lists, Power BI); needs no core-system integration; has an owner who attends; has 2–3 completed real
examples; has a measurable result (time, errors, turnaround). Park cases needing core-system data, premium
connectors, or customer personal data beyond policy — log them for IT rather than dropping them silently.

---

## 7. Program assets to build in Month 0

1. `ops-case-intake` skill (from §3) — built: [skills/ops-case-intake/SKILL.md](skills/ops-case-intake/SKILL.md).
   Upload the `SKILL.md` file directly (no ZIP needed): Copilot Chat > Agents > More agents > Add > Upload skill.
2. Demo skills: `excel-consolidate-reconcile`, `kpi-definitions` (for the Fabric agent), plus the demo flow.
3. One-page handouts: L1–L4 ladder & limits; "How to design a skill" (from `cs-skill-design.md`); "Test with
   golden examples".
4. SharePoint program site: Case Card library, Skill library (master copies, owner, version, review date),
   synthetic test-data folder.
5. Benefits log (simple list: case, owner, before/after minutes, error notes).

## Sources

- https://learn.microsoft.com/plugins/build-copilot-chat-skills
- https://learn.microsoft.com/microsoft-365/copilot/extensibility/declarative-agent-skills
- https://learn.microsoft.com/fabric/iq/connectors/agent-builder-overview
- https://learn.microsoft.com/fabric/iq/connectors/overview
- https://learn.microsoft.com/power-platform/architecture/key-concepts/copilot-studio-fabric/copilot-studio-fabric-analytics-agent
- https://github.com/mattpocock/skills (grill-me, grilling, grill-with-docs; MIT)
- pp-skill-system: `skills/powerplatform-triage/assets/skill-library/`, `references/cs-skill-design.md`,
  `references/use-case-archetypes.md`, `references/decision-trees/licensing-tiers.md`
