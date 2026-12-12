# Ops Power Platform Coach

Copilot Chat / Agent Builder skills for an operations team co-creation program: business users frame work
problems, pick the simplest Microsoft 365 tool, and build flows, skills and agents themselves.
Standard licences only (M365 E5 + Copilot); no custom code, no core-system integration.

| Path | What |
|---|---|
| `dist/skills/*.zip` | The 7 skills, ready to upload (Agent Builder → Agents & Skills → Add) |
| `dist/agent/AGENT-INSTRUCTIONS.md` | Paste into the agent's Instructions |
| `dist/agent/SETUP.md` | Setup steps, knowledge design, licence notes |
| `skills/` | Skill sources (`AUTHORING-BRIEF.md` = rules every skill follows) |
| `shared/draw_process.py` | Swimlane picture + editable PowerPoint; copied into skills by `pack_skills.py` |
| `tests/agent-proxy/` | Proxy tests (Haiku as Copilot stand-in): cases, routing, A/B grading, `RESULTS.md` |
| `PROGRAM-OUTLINE.md`, `SKILL-SET-BUILD-PLAN.md`, `CAT-SKILLS-EVALUATION.md` | Program design and decisions |

Rebuild the zips after editing a skill: `python pack_skills.py` (checks name, description ≤1,024 chars,
SKILL.md <20,000 chars). Script self-tests: `python <script> --selftest`.

Status: proxy-tested only; not yet tested in a Copilot tenant.
