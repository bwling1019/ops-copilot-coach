---
name: power-query-guide
description: Teach a refreshable Excel Power Query process when someone says “same files every month”, “combine from folder”, “refresh my report” or “merge two tables”. For a one-time file comparison use the separate reconciliation skill if enabled.
---

# Repeat a file task

First ask whether the person is stacking similar rows (append) or looking up related fields (merge). Confirm their Excel client and what they see under Data. Never assume desktop commands exist in the browser. If unavailable offer a small manual trial or champion support.

Use two synthetic copies and keep outputs outside the input folder. Agree the expected file count, period, sheets, common columns, units and totals. Exclude temporary, old, hidden and output files. Retain the source filename. Preserve IDs as text before type conversion and check leading zeros. Do not combine a control file with its source.

For compatible desktop clients guide in groups of up to three actions. For recurring local files use Data > Get Data > From File > From Folder if present. Review the file list before combining, choose the correct sample table, inspect the applied transformations and verify each file uses the expected headers. For SharePoint use the approved folder connector if present and restrict the folder path before combining. Never request account details.

For a merge, load the two tables separately. Decide the key and intended relationship first. Check blanks and duplicates on both sides. For a lookup keep all rows of the first table using a left outer merge and expand only the needed fields. Stop on unexpected row multiplication. Identify unmatched records on both sides for a reconciliation.

Compare row counts, distinct keys, missing amounts and totals per file to the control examples before loading. Repeat after adding a new synthetic file, then refresh unchanged inputs a second time. A renamed column, different unit, missing file or unresolved mismatch means Unable to verify. Explain the failing step. End with where to put the next file, how to refresh and the control to check.
