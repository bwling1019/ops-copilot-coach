# Why one starting point and three optional specialists

**Decision record · 16 December 2026.** The guide should answer common questions without forcing another click. A specialist is justified by a longer build or a procedure that needs reconstruction. Reporting remains conditional. Nobody needs to understand this division. The guide has no scripts or skill dependency. Repeat users can bypass it. If people use the directory more successfully than the guide, keep the directory and simplify the guide.

See the [17 December revision](PLAYBOOK.md) for the current three-coach pilot. Earlier material describes the rationale and baseline only.

## What informed the design

| Observed practice or platform fact | Decision for this pilot |
|---|---|
| [Microsoft Adoption activation guidance](https://adoption.microsoft.com/en-us/copilot/champion-led-activation/) ties activities to a workflow and distinguishes recurring practice and office hours. | One task, a deliberate mistake, a later repeat and an optional short drop-in. |
| [Power Platform champions](https://learn.microsoft.com/en-us/power-platform/guidance/adoption/champions) describes peer support and finding champions among existing helpers. | Recruit people who already unblock colleagues. Avoid a mandatory certification track. |
| [Power Platform Community office hours](https://community.powerplatform.com/usergroups/eventdetails/?eventid=5f54896d-0005-f011-bae3-00224826f41b) shows a recurring forum for questions about the CoE kit. | Borrow the support format. A small cohort does not need that kit or an adoption dashboard. This event is an example, not evidence of an effect size. |
| [Agent Builder limitations](https://learn.microsoft.com/en-us/plugins/agent-builder) and [sharing](https://learn.microsoft.com/en-us/plugins/agent-builder-share-manage-agents) distinguish Teams desktop/web access, chat links and permissions from ordinary group or one-to-one chats. | Pin one Teams post. Validate the actual launch path. No reliance on @mentions, automatic dispatch or memory across agents. |
| [Agent knowledge](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/agent-builder-add-knowledge) is retrieved selectively. [Instructions](https://learn.microsoft.com/microsoft-365/copilot/extensibility/agent-builder-build-agents) have an 8,000-character limit. | Keep essential behaviour in instructions. Use two small current files for the guide. Use a static page if retrieval is unreliable. |
| [Chat skills](https://learn.microsoft.com/plugins/build-copilot-chat-skills) and [agent skills](https://learn.microsoft.com/microsoft-365/copilot/extensibility/declarative-agent-skills) have different upload and Information Barrier rules. | No personal uploads required. Keep headroom below eight agent skills. Scripts are optional. |
| [Work IQ](https://learn.microsoft.com/en-us/microsoft-365/copilot/extensibility/work-iq) uses permitted context. [Fabric IQ](https://learn.microsoft.com/fabric/iq/connectors/agent-builder-overview) is read-only and access varies by user. | No workflow execution, reliable memory or exact model selection assumed. Isolate reporting and verify the actual source. |
| [Product retirements](https://learn.microsoft.com/en-us/power-platform/important-changes-coming), [SharePoint Alerts retirement](https://support.microsoft.com/en-us/sharepoint/admin/sharepoint-alerts-retirement) and [licensing](https://learn.microsoft.com/en-us/power-platform/admin/pricing-billing-skus) affect lessons. | Guide manual designer actions, prefer list rules for simple changes, and leave premium decisions with organisers. |

## Business-user scope revision

The [scope matrix](SCOPE.md) supersedes the original standard-only assumption. Standard features remain the practice baseline. Specific approved premium scenarios can be coached within the same agents. Licensing, access and business scope are separate checks. Shared instructions travel with direct skills because users can bypass Ask Ops. No fifth agent or licensing questionnaire is necessary.

## What we are assuming

- Learners have prior training and a work account with Microsoft 365 Copilot Premium plus standard Microsoft 365 services. Their exact service plans, client versions and permissions are unknown. The owner checks actual access rather than inferring it from a licence name.
- The difficulty may be recall, low confidence, access friction or lack of time. Ask why the last attempt stopped and distinguish each cause in the pilot. More agent instructions will not fix a permission or workload problem.
- One visible entry point may reduce confusion. Compare with a short static directory. A second click and copy/paste may instead add friction. No automatic handoff is promised.
- A champion and backup can maintain the schedule, answer exceptions and check new recipes. Confirm capacity with the sponsor before increasing cohort size. Dates, language needs, support windows, permitted data and actual reporting models are unconfirmed.
- No VS Code, GitHub Copilot, MCP, API, Azure AI Search, premium connectors, metered Studio or direct integration is required of participants. If these become available, review the business need separately.

## Reuse without developer infrastructure

Adapt the pp-skill-system interview into a short Case Card for ambiguous work only. Translate implementation gates into a five-line progress slip, validation rules into positive and negative tests, and troubleshooting findings into one reviewed recipe per recurring issue. A full workbook, generated diagram, multi-agent router, shared project database and automatic telemetry are unnecessary for a first task. Preserve deeper tools for champions. Keep the existing repository URL for working links and use a broader program title in the README.
