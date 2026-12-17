# Feature map and session handoff

**Start here.** Operations colleagues need help applying training after a delay. They work in Microsoft 365, perform the changes themselves and practise with invented data. This repository supplies coaching materials. No live deployment state, local approvals, private contact directory or participant records belong here.

## Recover the current state

1. Run `git status -sb`, `git log -1 --oneline` and `gh pr status`. PR #1 merged the earlier four-agent design. This revision starts on `codex/process-to-solution`. Check the live base and head before editing. See the [practical guide](program/PLAYBOOK.md) for decisions and limitations.
2. Read [program outcomes](PROGRAM-OUTLINE.md), [decisions and assumptions](program/DESIGN.md) and [scope](program/SCOPE.md). Pilot status is **tenant unverified**. Earlier proxy scores apply to the old seven-skill layout only.
3. Find the behaviour below. Edit the owning source, add a counterexample in [pilot checks](tests/PILOT.md) or the relevant script self-test, rebuild and run [release checks](SKILL-SET-BUILD-PLAN.md). Never hand-edit ZIPs or marked scope copies.
4. Follow [organiser setup](dist/agent/SETUP.md) for the enabled subset. Replacing a repository file does not update a deployed agent. Reapply valid local approvals privately and test as a learner. Record unresolved assumptions in the decision record.

## From a question to its owner

| User need | Owning component and editable source | Result or next dependency |
|---|---|---|
| Start in Teams | [Pinned message](dist/participant/Teams-post.txt) → [Ask Ops](dist/agent/ASK-OPS.md) | Copilot link, no bot or automatic chat transfer |
| Clinic details, general questions, finding help | [Welcome](dist/knowledge/Welcome.txt), [local directory template](dist/knowledge/Program%20details.txt) | Direct answer or one starter. [Static fallback](dist/participant/Directory.txt) if retrieval fails |
| Frame a repetitive task | [Build instructions](dist/agent/AGENT-INSTRUCTIONS.md) → [ops-case-intake](skills/ops-case-intake/SKILL.md) | Case Card for complex cases. [Patterns](skills/ops-case-intake/references/patterns.md) |
| Choose tools, including conditional AI Builder and Copilot Studio | [pp-advisor](skills/pp-advisor/SKILL.md) and [decision guide](skills/pp-advisor/references/decision-guide.md) | Build gives a short plan. Power Apps is an optional champion topic. No standalone app or Studio builder |
| Tracker, form, list rule or view | [lists-guide](skills/lists-guide/SKILL.md) | Check field types, exclusions and dates with the [clinic exercise](program/CLINIC.md) |
| Scheduled or event-driven flow | [flow-guide](skills/flow-guide/SKILL.md) and [designer details](skills/flow-guide/references/pa-behaviour.md) | Small manual changes and observed results |
| Broken flow | [flow-fix](skills/flow-fix/SKILL.md) and [symptoms](skills/flow-fix/references/known-errors.md) | Isolate a safe failure then retest |
| Verify and resume | [outcome-check](skills/outcome-check/SKILL.md) and [progress slip](dist/participant/Progress.txt) | Pass, Fail or Unable to verify. User saves the last check |
| Combine or reconcile once | Native Excel first. Champion utility [excel-consolidate-reconcile](skills/excel-consolidate-reconcile/SKILL.md) | [Comparison script](skills/excel-consolidate-reconcile/scripts/consolidate.py) rejects invalid amounts and ambiguous keys |
| Repeat file preparation | [power-query-guide](skills/power-query-guide/SKILL.md) | Manual refresh and row/amount controls |
| Explain a metric | [Insights instructions](dist/agent/INSIGHTS.md) → [kpi-review](skills/kpi-review/SKILL.md) | Verify permitted Fabric report or practise on invented figures |
| Document an existing flow | Champion [flow-to-guide](skills/flow-to-guide/SKILL.md), [parser](skills/flow-to-guide/scripts/walk_flow.py), [checks](skills/flow-to-guide/references/guardrails.md) | Reviewed synthetic subset only. Stop on unsupported steps |
| Create a reusable instruction skill | Process [skill-coach](skills/skill-coach/SKILL.md), [rubric](skills/skill-coach/references/rubric.md), [test pack](skills/skill-coach/references/test-pack.md) | Instructions only, never generate a script |
| Document an SOP or improve a demonstration | [Process instructions](dist/agent/PROCESS.md) → [process-documenter](skills/process-documenter/SKILL.md) | [Word generator](skills/process-documenter/scripts/manual.py) and [evidence tests](tests/test_manual.py) |
| Combine tools and test boundaries | Build → pp-advisor [combinations](skills/pp-advisor/references/combinations.md) | Confirm manual and automated steps before building |
| Create a knowledge agent | Build → [agent-builder-guide](skills/agent-builder-guide/SKILL.md) | Process drafts a custom skill only when justified |

## Cross-cutting changes

- **Scope or escalation** — edit [shared/business-scope.md](shared/business-scope.md) once. [pack_skills.py](pack_skills.py) embeds it in three core agent files and the optional Insights definition and all SKILL.md files, then creates [ZIPs](dist/skills). Check conflicting examples, support files and parser behaviour. [check_release.py](tests/check_release.py) checks propagation and map coverage.
- **Process pictures** — edit [shared/draw_process.py](shared/draw_process.py). Packaging copies it to intake and advisor. Text is the fallback.
- **New skill** — follow the [brief](skills/AUTHORING-BRIEF.md). Add its source link here, register it in the [deployment map](dist/agent/SETUP.md), add the trigger to the owning agent and a negative routing case. For a champion-only tool update the explicit release-check exemption. Preserve the eight-skill ceiling.
- **Program changes** — update the outline and relevant learner material. Keep actual dates, tenant approvals and live links in the private deployed copies. Test broken links and revoked access. Participant-facing knowledge excludes this developer map.
