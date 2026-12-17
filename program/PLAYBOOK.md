# From a demonstration to a tested solution

Decision revision · 17 December 2026. The proposed pilot uses three coaches. Build and Process are the short directory names. No tenant results are claimed.

## Try this in a clinic

| Start with | Ask | Leave with |
|---|---|---|
| Ask Ops | “I keep combining files and chasing exceptions. Where do I begin?” | One safe next step. If the method is unclear, open Process and paste the starter |
| Process and Skill Coach | “Here are numbered practice screenshots and my notes. Draft an SOP, flag gaps and suggest one improvement.” | Confirmed procedure and a short brief for Build |
| Solution Coach | “Design the simplest combination. Show who checks the data and what can fail. Then guide me one step at a time.” | Working practice example, tests and private progress slip |
| Process again | “Document the tested version so a colleague can repeat it. Is any part worth saving as a skill?” | Illustrated guide, peer test and optional instruction skill |

For a short task skip the interview. If a formula, list view or native edit solves it, stop there. Keep synthetic evidence private. Use [this capture sheet](../dist/participant/Capture.txt). If the screenshots remain inside a Word file and cannot be read, supply separate approved images or keep labelled placeholders.

### Worked example · weekly exceptions

1. Demonstrate two invented input files. Confirm what counts as one record, which period to include and how to treat missing amounts. Mark manual decisions.
2. Build proposes an approved SharePoint folder and Excel Power Query. Keep control and output files separate. A person refreshes, verifies the latest period, row counts and totals, and holds exceptions. Record an Office Script for formatting only if approved and useful.
3. When commentary repeats, Process drafts instructions using checked totals and an example of uncertainty. Test a new month and a missing file. A person reviews the draft and saves an approved output. Only that explicit handoff can trigger distribution in this design.
4. Build guides a flow with a practice mailbox and a unique batch ID. Test twice and hold stale or duplicate batches. Compare the actual message to the expected output. A successful run alone is insufficient.
5. Process captures the new steps. Another learner repeats them on changed files. Compare elapsed time including checks, missed exceptions, manual steps and intervention. Drop any component whose upkeep outweighs its benefit.

For a document library, keep approved procedures and archived drafts separate. Use a scheduled review reminder, human sign-off and a grounded Q&A agent only if needed. Test a revised document and a restricted user independently. See [16 candidate combinations](../skills/pp-advisor/references/combinations.md).

## Capability decisions and sources

- [Excel recording](https://support.microsoft.com/en-us/excel/copilot/copilot-in-excel-record-a-skill) and [PowerPoint recording](https://support.microsoft.com/en-us/powerpoint/copilot/record-skill-copilot-powerpoint) can help create reusable instructions where enabled. Verify missed actions. No general Word recorder assumed. [Chat skill creation](https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot) can use a confirmed conversation.
- [Office Scripts with flows](https://learn.microsoft.com/en-us/office/dev/scripts/develop/power-automate-integration) is distinct from AI skill recording. Only approved native recordings or reviewed scripts qualify. [Refresh limitations](https://learn.microsoft.com/en-us/office/dev/scripts/testing/power-automate-troubleshooting) rule out generic unattended Power Query refresh via Run script. Verify the current period independently.
- [Microsoft Skill Recorder](https://github.com/microsoft/skill-recorder) inspires the review process. No installation, desktop monitoring or one-frame-per-second video processing is assumed. [Clipchamp Copilot](https://support.microsoft.com/en-us/clipchamp/frequently-asked-questions-about-copilot-in-the-clipchamp-video-player) relies on transcripts. [Task mining](https://learn.microsoft.com/power-automate/process-advisor-overview) is a CoE feasibility question about approved software, permissions, capacity and evidence export.
- Check the [SharePoint creation experience](https://support.microsoft.com/en-us/sharepoint/copilot-in-sharepoint/get-started-with-agents-in-sharepoint) before promising skill attachment. Personal Chat skills have no assumed unattended flow invocation. Use a human checkpoint or separately approved Studio path.
- [Fabric IQ](https://learn.microsoft.com/en-us/fabric/iq/connectors/overview) can query measures using DAX. Do not assume access to every measure expression. [Chat limitations](https://learn.microsoft.com/fabric/iq/connectors/m365-copilot-overview) include unsupported dashboard artifacts and possible use of context beyond a report. Start with native Chat. Prefer a shared glossary per domain plus a short note per report with source, filters, grain, currency, cut-off, exclusions, owner and known answers. Avoid a separate ontology per report unless tests show unresolved business meaning.
- [CAT reconciliation](https://github.com/microsoft/cat-agent-skills/blob/main/submissions/accounting-for-cowork/skills/reconciliation/SKILL.md), [CAT model review](https://github.com/microsoft/cat-agent-skills/blob/main/src/content/skills/power-bi-model-review.md) and [Microsoft Fabric IQ skill](https://github.com/microsoft/skills-for-fabric/blob/main/skills/fabriciq/SKILL.md) are design references for exception classification, model hygiene and source selection. Their inclusion provides no comparative evidence or approval for MCP.

The [scope matrix](SCOPE.md) governs all paths. Pilot with [comparative tests](../tests/PILOT.md) before expanding.
