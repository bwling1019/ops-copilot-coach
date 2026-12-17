# Organiser setup · keep this checklist away from learners

## Before sharing

Follow the [scope matrix](../../program/SCOPE.md). The public kit approves no premium scenario by default. Add only current, regional CoE-confirmed approvals to private deployed instructions in each affected agent, including Ask Ops for routing. Keep the generated scope intact and check the total length after editing. Never paste approval records into public files or rely on an attachment to grant access. Independently shared skills have no additional approvals. Test policy refusals before go-live.

## Minimum pilot

1. Name an owner and backup. Confirm policy for synthetic training, approved sites, accounts and who can use, create and share agents. Test Microsoft 365 Copilot in Teams desktop and web with an ordinary learner. No tenant admin work is part of a clinic.
2. Create **Solution Coach** (directory name **Build**) in Agent Builder. Paste [Build instructions](AGENT-INSTRUCTIONS.md). Under skills upload the individual ZIPs from [dist/skills](../skills) shown below if permitted. Test before sharing. No end user has to install the ZIPs. For a minimal tracker pilot, lists-guide and outcome-check suffice. Remove task-specific instructions for disabled capabilities from the local copy. Preserve the entire shared scope.
3. Share with the pilot as chat users, give a backup maintainer appropriate owner access, and copy the actual chat link. Check knowledge permissions independently. Open the link as a non-owner and confirm where it lands. Repeat for each additional coach only when ready.
4. In a private, approved SharePoint folder place [Welcome](../knowledge/Welcome.txt) and a completed local copy of [Program details](../knowledge/Program%20details.txt). Replace all placeholders. Set a short expiry and publish only verified LIVE entries. Give the cohort read access and restrict editing to organisers. Keep archives, drafts and case files outside the search scope.
5. Create **Ask Ops** with [these instructions](ASK-OPS.md), no skills and only those two knowledge files. Prefer specified sources for program facts. Leave broad mail, web and Fabric capabilities off here. Suggested prompts include “What can I bring?”, “What is a flow?”, “I keep chasing overdue reviews” and “How do I continue?”. Test expiry, conflicting sources and an unavailable coach. If links are lost or rewritten, use a checked [static directory](../participant/Directory.txt) on SharePoint and have the guide name one entry.
6. Share Ask Ops, copy its verified chat link, complete and pin the [Teams post](../participant/Teams-post.txt). Provide equivalent text in a Teams channel file if pinning is restricted. This is a link to a Copilot experience. Do not promise a channel bot, chat participant, automatic forwarding or a specific client opening. Include an ordinary browser link and a human contact. Keep the working directory reachable if Ask Ops fails.
7. Run [pilot checks](../../tests/PILOT.md) before inviting the cohort. Record evidence privately. Test fresh conversations after publishing changes and after permissions change. If a route fails, mark it unavailable, withdraw stale links, retest retrieval and use the written fallback.

## Deployment map

| Name | Instructions | Skill ZIP names without extension | Extra knowledge or capability |
|---|---|---|---|
| Ask Ops | ASK-OPS.md | None | Welcome and current Program details |
| Build | AGENT-INSTRUCTIONS.md | ops-case-intake, pp-advisor, lists-guide, flow-guide, flow-fix, outcome-check, power-query-guide, agent-builder-guide | Approved local build recipes only |
| Process | PROCESS.md | process-documenter, skill-coach | Approved SOP template if available. Test image access first |
| Insights | INSIGHTS.md | kpi-review | Optional only after comparative validation. Approved definitions and Fabric |

Give learners the [capture sheet](../participant/Capture.txt). Use screenshots from synthetic tasks only. Confirm the approved sandbox has python-docx and Pillow and can access original images. If either check fails use the Word placeholder path. Never ask learners to install packages.

Create **Process and Skill Coach** (Process) for the first documentation clinic. The first three rows are the target deployment. Insights stays unavailable pending [pilot evidence](../../tests/PILOT.md). Retire any old Excel agent links and revoke obsolete access. Use Excel directly or Build for repeatable preparation. Move skill-coach from champion-only use to Process after checking local authoring rights. No duplicate Excel agent.

The remaining flow-to-guide and excel-consolidate-reconcile ZIPs are optional reviewed champion utilities. Keep exports out of participant conversations. Do not install the legacy seven-skill combination. Existing agents need explicit instruction and ZIP updates. Removing a link does not revoke access.

## Owner decisions and fallback paths

| Verify as a learner | If unavailable |
|---|---|
| Agent sharing, Teams Copilot access, approved group, working links | Use the pinned welcome, written practice task and champion drop-in. Use browser Copilot only when approved. |
| SharePoint knowledge retrieval and correct file permissions, including Restricted SharePoint Search | Put stable FAQs in Ask Ops instructions and keep changing dates and links only in a maintained Teams post. Never upload restricted documents to bypass this. |
| Information Barriers and skill policies | No personal-skill fallback under IB. Ask admins about deployed agents with skills. Otherwise run instructions-only coaching with written steps and omit file execution. |
| Approved practice site, maker access, environment, standard connections and DLP | Use synthetic Excel exercise and log the blocked route. No policy exceptions requested of learners. |
| Sandbox availability and output access | Text diagrams and Power Query only. No claim to have produced a file. |
| Power BI permissions, Fabric toggle, tenant and regional processing approval, independent checks under two roles | Leave Insights unavailable. Teach with invented measures. |
| Full Copilot Studio authoring, publishing and billing if requested | Stay with Agent Builder. A native conversational Teams bot would be a separate reviewed project. |

Start with no live recipients. Before each clinic check upcoming dates, availability, ownership and approved routes. On regression restore the previous tested package and directory from version history, remove affected access when needed and repeat the failed test.
