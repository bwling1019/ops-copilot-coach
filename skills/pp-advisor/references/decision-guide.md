# PP Advisor decision guide

Common operations needs, the simplest fit, when to step up, and what to watch. Use the **simplest fit**
first. The ladder order is: Excel/Word/Outlook with Copilot, saved prompt, Copilot skill, Agent Builder agent,
SharePoint list + views, human-in-the-loop handoff, Power Automate flow (standard connectors), Power Apps
canvas app over a SharePoint list.

| Need | Simplest fit | Step up when | Watch out |
|---|---|---|---|
| **Reminders** (review dates, due items, chase-ups) | One person, few items: a calendar or Outlook reminder. A list with a Due date column and a "Due soon" view. | Reminders must go out on time with nobody present, to several people: scheduled flow (standard Outlook/Teams) over the list | Scheduled flows have an owner; if the owner leaves, the flow stops. Name a backup owner |
| **Digests** (Monday summary, overdue list) | Saved prompt over the list or Excel the person opens | The digest must arrive by itself: scheduled flow that sends one message | One digest, not many messages. Decide what an empty week looks like |
| **Approvals** | Only if someone must say yes or no and a trail matters. A list item + the standard Approvals connector | Several approval stages, delegation or reporting needs | Plan for an approver who is away or silent. Approvers who only approve need no premium licence. If nobody decides anything, it is a form plus a notification, not an approval |
| **Tracking issues, cases, items** | SharePoint list with owner, status and views | People need a guided entry screen or a mobile form: canvas app over the same list. Reminders: a flow | Add Status and Owner from day one. One owner per item. Avoid a spreadsheet shared by many people editing at once |
| **Collecting data from people** | A Microsoft Form (or list form) feeding a list or Excel | Entry needs rules across fields, lookups, or a purpose-built screen: canvas app | Ask who enters, on what device, and what a wrong entry costs. Don't collect personal data you don't need |
| **Document review cycles** | List or library with a Due date and Status; Copilot to summarise changes | Reminders on review dates, or an approval step: flow. Staff questions over the documents: Agent Builder agent | Retention labels and records settings are set up by the records team; note it as an open item, not a build |
| **Combining Excel files** | Power Query in Excel for a monthly refresh; a skill for a one-off with control totals | Same combine every month and several people need it: Power Query query shared in a team workbook | Recommend excel-consolidate-reconcile for one-off or breaks list. Check file layouts first; a changed column name breaks a refresh |
| **KPI questions on a Power BI report** | Agent Builder agent over the Power BI data (via Fabric); the user only sees what they already have access to | Definitions are disputed or data needs fixing: that is a report/model change, take it to the program team | An agent answers questions; it does not change reports. Put definitions in the agent's instructions |
| **Drafting reports and commentary** | Saved prompt in Copilot Chat with the data and last period's example | Same method each period on uploaded files, producing a Word or Excel file: Copilot skill | Always review figures; Copilot drafts, a person signs off. Use masked samples |
| **Procedure Q&A** (staff asking how to do things) | Agent Builder agent with SharePoint knowledge | Answers must be exact and change daily, or the procedure is not written down: fix the documents first | Only works as well as the documents; keep one current version. The agent should say when it doesn't know. Put in its instructions: cite the document and page for every answer; for learning, offer a 5-question quiz on a chosen procedure with answers and page references. Check the knowledge limits in your tenant (number of SharePoint files) before pointing it at a large library |
| **Anything pulled from a core system** | Not possible directly. Someone exports to Excel/CSV, then use Copilot, Power Query or a flow on the file | The export must be automatic: flag to the program team (likely needs a premium connector or IT help) | Don't promise it. Narrow the case to what the exported file allows |
| **Copy a Copilot result into a system** | Human-in-the-loop handoff: user pastes the result into a known list item or sends it to a known mailbox; a flow reacts | The paste step itself becomes the pain (many a day): rethink the design with ops-case-intake | List and email triggers are not instant; they check on a polling interval, so allow a few minutes |

## Quick pushbacks

| They say | Usually better |
|---|---|
| "Build an app" | A list with a saved view first; add the app if entry or phone use is the real problem |
| "Build an agent" | A saved prompt if only one person asks; an agent when several people ask the same documents |
| "Automate it" | Check frequency and cost of slipping; monthly and five minutes is rarely worth a flow |
| "Approval workflow" | Ask who actually says no. If nobody, use a form plus a notification |
| "Copilot Studio" | Not by default; needs Copilot Credits to be confirmed first. Agent Builder or a flow usually does it |

## Verified platform notes (Microsoft Learn, checked 2026-12-12)

- Three cloud flow types: automated (starts on an event), instant (starts from a button), scheduled (runs
  at a set time or on a recurrence). Scheduled flows use a **Recurrence** trigger with interval and frequency
  (for example every 1 week, on chosen days and times), with a time zone and start time.
  Source: https://learn.microsoft.com/power-automate/run-scheduled-tasks
  and https://learn.microsoft.com/power-automate/create-cloud-flow-without-copilot (cloud flow types).
- SharePoint triggers can start a flow when an item is created, or created or modified, in a list; the
  Approvals tutorial starts from "When an item is created".
  Source: https://learn.microsoft.com/sharepoint/dev/business-apps/power-automate/sharepoint-connector-actions-triggers
  and https://learn.microsoft.com/power-automate/modern-approvals
- Office 365 Outlook trigger "When a new email arrives (V3)" starts an automated flow.
  Source: https://learn.microsoft.com/power-automate/triggers-introduction
- Event-based triggers are polling, not real-time, so a new list item or email can take several minutes
  to start a flow; the default polling interval varies by connector.
  Source: https://learn.microsoft.com/power-automate/troubleshoot-flow-errors (Trigger issues)
- SharePoint triggers such as "When a file is created or modified" do not fire for changes in a subfolder.
  Source: https://learn.microsoft.com/troubleshoot/power-platform/power-automate/flow-run-issues/triggers-troubleshoot
- A flow can run more than once for one event in rare cases; design it to cope with duplicate input (for
  example check whether the item already exists).
  Source: https://learn.microsoft.com/troubleshoot/power-platform/power-automate/flow-run-issues/triggers-troubleshoot

## Rules that come from the program brief (not from Learn; do not change)

- Skills run in a sandbox with no network, cannot update SharePoint in place or call connectors, and save
  generated files to the user's OneDrive.
- Copilot in the Power Automate designer was retired on 30 Nov 2026; Copilot in Power Apps Studio in Jan 2026.
- Licence list: see SKILL.md, applied exactly.

## Left out because not verified

Exact polling intervals per connector, list item limits, flow run quotas and any prices: say "check in your tenant".

## Verified patterns (Microsoft Learn, checked 2026-12-12)

**Before L4, check for a built-in feature** (no build at all): SharePoint list alerts and rules, version
history, retention labels, Power Query. Verified patterns (Microsoft Learn, 2026-12-12):
- *Retention that starts after review:* a retention label can **start the retention period when the
  item is labelled**. One label per document type, applied by the reviewer at review (no build), starts
  the clock at review. A flow can apply it too (action "Apply a Retention Label on the item", Microsoft 365
  compliance connector; whether that connector is premium is not confirmed, so flag it for the program
  team before choosing the flow). A label can also mark
  the item as a record, which blocks edits and deletion. The records team creates and publishes labels.
  Avoid "run a Power Automate flow at the end of the retention period": it needs a premium plan.
  (learn.microsoft.com/purview/retention, learn.microsoft.com/purview/retention-label-flow)
- *Data from a system with no connection:* the person exports the file by hand into a set SharePoint or
  OneDrive folder; a skill or Power Query does the rest. A person can also paste a Copilot result into a
  known list or file that starts a flow. Partly manual is fine when the licence blocks full automation.

