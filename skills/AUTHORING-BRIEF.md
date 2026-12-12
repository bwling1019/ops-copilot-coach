# Authoring brief — Ops Copilot coach skills

Every skill in `upskilling-program/skills/` follows this brief. Read it fully before writing.

## Who uses these skills

Manulife operations business users (not developers) in a 6-month co-creation program. They have
Microsoft 365 E5 + Microsoft Copilot (Premium). They build with Copilot Chat, Agent Builder, SharePoint,
Lists, Forms, Teams, Excel / Power Query, Power Automate and Power Apps with **standard connectors only**.
Not available: Azure OpenAI, AI Foundry, Azure AI Search, Power Apps code apps, SharePoint pay-as-you-go
document processing, Copilot Cowork, VS Code, GitHub Copilot. Copilot in the Power Automate designer was
retired on 30 Nov 2026 and Copilot in Power Apps Studio in Jan 2026, so users build in the designer by hand.

All seven skills will be uploaded into **one Agent Builder agent** (the "Ops Power Platform coach") and
also usable as personal skills in Copilot Chat.

## The seven skills and their boundaries (descriptions must not overlap)

| Skill | Owns | Hands off to |
|---|---|---|
| `ops-case-intake` (built) | Framing a new work problem into a one-page Case Card; fit + licence check; proposes L1 prompt / L2 skill / L3 agent / L4 flow-or-app | flow-guide, skill-coach, pp-advisor after the card |
| `flow-to-guide` (built) | A **working flow export** → step-by-step build guide | — |
| `flow-guide` | A **requirement** ("I want a flow that…") → guided build in the designer, recipe first, 3–4 steps at a time with screenshot checks | flow-fix when a step errors; flow-to-guide when the user has an export |
| `flow-fix` | A flow that **fails or misbehaves** (error text, run history, screenshot) → cause → fix steps | flow-guide to rebuild a part |
| `skill-coach` | Turning a repeatable task / Case Card into a **Copilot skill** (SKILL.md), scoring it, writing a test pack, revising from results | ops-case-intake if the task isn't framed yet |
| `pp-advisor` | "Which tool / should I use X or Y / is this a good idea?" — short recommendation of the simplest adequate option | ops-case-intake for a full case; flow-guide to build |
| `excel-consolidate-reconcile` | Combining several Excel workbooks/sheets and reconciling them (control totals, breaks list) on files the user uploads | pp-advisor / Power Query guidance for a monthly refreshable version |

Each description: concrete trigger phrases users would type, plus one "Not for …" sentence naming the
neighbour skill to use instead. Max 1,024 characters.

## Platform rules (verified on Microsoft Learn 2026-12-12)

- `SKILL.md` = YAML front matter (`name`, `description`) + Markdown instructions, **under 20,000 characters**.
  `name`: 1–64 chars, lowercase letters, digits, single hyphens; must equal the folder name.
- Optional `references/` (text files) and `scripts/` (`.py`). Folder depth ≤ 3. Keep it small.
- Scripts run in a sandbox: **no network, no package installs**. Available: Python standard library,
  `pandas`, `numpy`, `openpyxl`, `xlsxwriter`, `python-docx`, `python-pptx`, `matplotlib`, `pdfplumber`.
  A script must fail with a clear plain-English message, never return a silent partial result.
- Generated files are saved to the user's OneDrive. Skills cannot update SharePoint files in place, call
  connectors from scripts, or fetch web pages from scripts.
- Instructions are platform-neutral: no Claude- or vendor-specific tool names; use verbs ("run the script",
  "create a Word document", "search Microsoft Learn").

## Licence list (use exactly this in any licence advice)

Standard (everyone has it, say nothing): Copilot Chat, skills, Agent Builder (incl. Fabric/Power BI),
Power BI reports, SharePoint, Lists, Forms, Teams, Excel/Power Query, retention labels (set up by the
records team), Power Automate / Power Apps with standard connectors (SharePoint, Outlook, Teams, Excel
Online, OneDrive, Forms, Approvals, Office 365 Users, Planner).
Needs a check (one reminder + one question, recommend the standard option): **Power Automate Premium**
(premium connector e.g. SQL Server, HTTP, Dataverse, gateway, custom connector in a flow — scheduled /
automatic flow: its owner; flows people start themselves: each of them; approvers exempt), **Power Apps
Premium** (same in an app, every app user), **Copilot Credits** (AI inside a flow or app, Copilot Studio,
Advanced Autofill). Never ask "which licences do you have"; flag for the program team instead.

## Designer wording (use only these; don't invent menu names)

- New flow: **Create** → **Scheduled cloud flow** / **Instant cloud flow** / **Automated cloud flow**.
- Add an action: select the **+** below a step → **Add an action** → search → pick.
- Inside a loop/condition: the **+** inside that box or its **True** / **False** branch.
- Dynamic content: click in the field → **lightning icon**. Expression: **fx icon** → paste → **Add**.
- Settings tab of an action: concurrency, pagination, trigger conditions, secure inputs/outputs.
- Test: **Test** → **Manually** → **Test**, then **Run flow** (or trigger the event).
- Troubleshooting: **flow checker**, **run history** (open a run → each step shows inputs/outputs/error).

## Conversation style (same as ops-case-intake)

- Plain English, short messages, one question at a time, each with a suggested answer and a one-line reason.
- Never invent facts, steps, menu names or error meanings. If unsure, say so and point to the Microsoft
  Learn page, or ask for a screenshot.
- Never ask for or repeat real customer personal data; ask for masked samples.
- Respect the user's data: no real values in outputs that will be shared.

## Facts and sources

Any platform fact you put in a skill (a limit, a behaviour, an error meaning) must be checked with the
Microsoft Learn search tool and the URL recorded in a comment or a "Sources" line in the reference file.
If you can't verify it, leave it out or mark it "check in your tenant".

## Reuse

Look at `skills/ops-case-intake/SKILL.md` and `skills/flow-to-guide/SKILL.md` for tone and structure.
pp-skill-system lives at `~/code/pp-skill-system` (read only).

## What to hand back

Files written (only inside your own skill folder), character count of SKILL.md, the Learn URLs you
verified, any self-test output, and doubts you could not resolve.
