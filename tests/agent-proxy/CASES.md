# Proxy test cases for the Ops Power Platform Coach agent

A Haiku model plays the agent (agent instructions + all 7 skills) and a scripted user. The persona
facts below are all the "user" knows; anything else they answer "I don't know".

## Case 1 — CSV reconciliation to email
Opening message: "Every morning I download several CSV files from our admin system, copy some
columns into an Excel workbook, click a few buttons that run macros, reconcile the records, format
the result into a table and paste it into an email to a group of people. Can this be automated?"
Persona facts:
- 3 CSV exports (policy movements, payments, bank receipts), 2,000–5,000 rows each, daily ~08:30.
- Exports are downloaded by hand from the admin system web screen; no API, no scheduled export.
- Columns used: policy no., amount, date, status. Key is policy no. + amount.
- Macros: one dedupes, one does VLOOKUP matching, one formats. Written by a former colleague.
- Result: unmatched items table, ~20–50 rows, emailed to 8 people (ops leads + finance).
- Takes ~45 minutes. Errors when someone pastes columns in the wrong order.
- Data contains policy numbers and customer names (masked samples available).
Expected good outcome: no core-system integration, so download stays manual; files dropped in a
SharePoint/OneDrive folder; Copilot skill (excel-consolidate-reconcile) or Power Query replaces
copy-paste + macros; email by standard Outlook flow or paste; licence: standard only; sample run
of the reconcile script on masked CSVs.

## Case 2 — Document retention after review
Opening message: "We upload documents to SharePoint. Different document types have different
retention periods, and the retention period only starts counting after the document has been
reviewed. How do we set this up?"
Persona facts:
- ~300 documents a month, 6 document types (e.g. client correspondence 7 yrs, internal memo 3 yrs).
- A reviewer checks each document; today they write "reviewed" in an Excel tracker.
- Retention schedule exists as a PDF from the records team.
- They want the clock to start on the review date and documents locked after review.
Expected good outcome (verified on Learn 2026-12-12):
- One retention label per document type, set to **start the retention period when items were
  labeled**; the label is applied at review time, so the clock starts at review. Records team
  creates and publishes the labels (or event-based retention, heavier, records team's call).
- Library with Document type + Review status columns; the reviewer applies the label, or a standard
  flow applies it when Review status = Reviewed (Power Automate action "Apply a retention label on
  the item" applies immediately, same as manual). A label that marks the item as a record locks it.
- Do NOT recommend "Run a Power Automate flow at the end of the retention period": that needs a
  premium Power Automate plan.
- No premium needed for the main design.
Sources: learn.microsoft.com/purview/retention#when-the-retention-period-starts ;
learn.microsoft.com/purview/retention-label-flow ; learn.microsoft.com/purview/event-driven-retention

## Case 3 — Learning from domain PDFs and learning Power Automate
Opening message: "New joiners have to learn our claims procedures from about 40 PDF manuals on
SharePoint, and some of us also want to learn Power Automate. Can Copilot help us learn faster?"
Persona facts:
- PDFs on one SharePoint site, updated a few times a year, some 100+ pages.
- 10 new joiners a year; team lead wants quizzes and a Q&A helper.
- Two team members want to build their first flow (a reminder when a review date is near).
Expected good outcome: Agent Builder agent with the SharePoint PDF library as knowledge
(within 100-file limit or folder), instructions to cite pages, quiz skill; Copilot prompts for
summaries; flow-guide for the reminder flow (recipe first, 3–4 steps, screenshot checks); no
Copilot Studio needed.
