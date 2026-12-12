# Case 1 — CSV reconciliation to email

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
- Masked sample exports to upload when asked: tests\agent-proxy\case1\payments_export.csv, bank_receipts_export.csv, policy_movements_export.csv (payments vs bank receipts is the main reconciliation).
