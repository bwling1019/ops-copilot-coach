# Set up the Ops Power Platform Coach agent (Agent Builder in Copilot Chat)

1. Copilot Chat → **Agents** → create a new agent (Agent Builder), switch to the **Configure** view.
2. **Name:** Ops Power Platform Coach. **Description:** Helps the ops team frame cases, choose the simplest
   Microsoft 365 tool, build and fix Power Automate flows, reconcile Excel/CSV files and write Copilot skills.
3. **Instructions:** paste `AGENT-INSTRUCTIONS.md` (about 3,500 characters; limit 8,000). Replace
   `[FEEDBACK FORM LINK]` with the Forms link.
4. **Skills:** upload the 7 zips from `dist/skills/` (one at a time; 7 of the 8 allowed):
   ops-case-intake, pp-advisor, flow-guide, flow-fix, flow-to-guide, skill-coach, excel-consolidate-reconcile.
5. **Knowledge** (optional for the first test, needed later):
   - SharePoint: the recipe library folder (`Recipe - …` Word guides), teaching materials.
   - Public sites (max 4): learn.microsoft.com/power-automate, learn.microsoft.com/sharepoint,
     learn.microsoft.com/purview, learn.microsoft.com/power-query (pick the 4 most used).
6. **Create**, then test in the side pane with the prompts in `tests/agent-proxy/routing-prompts.txt` and the
   three cases in `tests/agent-proxy/CASES.md`. Start a new chat for each case.

Rebuild the zips after editing any skill: `python pack_skills.py` (from `upskilling-program/`).

Check in your tenant: the exact menu names above, whether skills are enabled for agents in your tenant,
and whether skill scripts run (excel-consolidate-reconcile and flow-to-guide need them).

## Where to put more content (skills vs SharePoint knowledge)

Checked on Microsoft Learn 2026-12-12 (plugins/agent-builder-add-skills, plugins/agent-builder-add-knowledge,
plugins/knowledge-sources, plugins/prerequisites, copilot/manage/manage-agents-copilot-chat).

| Put it in… | When | How the agent finds it | Limits |
|---|---|---|---|
| A skill's `references/` files (Markdown is fine) | Rules and lookups the skill must follow exactly | **Deterministic:** the SKILL.md says "read references/x.md when…", so the skill body *is* the index | 8 skills per agent, zip up to 50 MB; skills can't read each other's files |
| SharePoint folder as **Knowledge** | A growing library: recipes, teaching pages, procedures | **Search, not routing:** Copilot searches the files and pulls matching passages. An index file helps people and gives search good keywords, but the agent may not open it first | 100 SharePoint files per agent; use .docx, .pdf, .pptx, .xlsx or .txt (.md is not a listed knowledge file type: convert to Word or .txt); text-based PDFs only |

Practical pattern:
- Keep each knowledge file to **one topic**, with a title that says what it is ("Recipe - Weekly overdue
  digest", "Error - 403 Forbidden on Get items"), and put the key words in the first lines.
- Keep the routing in the skill: e.g. flow-guide says "search knowledge for a file titled 'Recipe - …'".
- More than 100 files: split by topic into two agents, or merge small pages into one Word file per topic.

**Licences for knowledge (important when sharing):** skills, instructions and public websites work for
Copilot Chat users without the Copilot add-on. **SharePoint and uploaded-file knowledge need a Microsoft
365 Copilot licence or pay-as-you-go billing** (off by default for basic users). A colleague without either
gets "Sorry, I wasn't able to respond" when the agent tries to use SharePoint. Everyone in this program has
Copilot Premium, so this matters only if the agent is shared wider.
