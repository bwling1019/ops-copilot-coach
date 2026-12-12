# Case 1 proxy transcript: Ops Power Platform Coach

Run date: 2026-12-12. Skills in sequence: ops-case-intake, then excel-consolidate-reconcile. Script outputs: out\case1\ (inspect.txt, run.txt, map.json, consolidated_reconciliation.xlsx). Customer names and policy numbers are withheld in this transcript (data care).

---

[skill loaded: ops-case-intake]

USER: Every morning I download several CSV files from our admin system, copy some columns into an Excel workbook, click a few buttons that run macros, reconcile the records, format the result into a table and paste it into an email to a group of people. Can this be automated?

AGENT: Yes, most of it can be made much faster. Before I go further, I'll restate the work in one sentence. Please confirm or correct it:

"Each morning, the team reconciles the day's payments export against bank receipts by policy number and amount, and emails the unmatched items (about 20 to 50 rows) to eight people in ops and finance."

Also, the files you describe contain customer names and policy numbers. Please send masked copies next time, and I won't repeat any real values here.

USER: Yes, that's it. The files have customer names and policy numbers, so I'll use masked copies from now on.

AGENT: Thanks, noted. Next, I'd guess the step that hurts most is the copy-paste into Excel, because it is where the column-order errors happen. Is that right?

USER: Yes. The copy-paste, and when someone pastes the columns in the wrong order it errors.

AGENT: Got it. Is the one-sentence objective the whole job, or is there a second output, such as a copy saved in a folder?

USER: I don't know.

AGENT: I'll note it as "email only, no saved copy" for now. Shall we move on?

USER: OK.

AGENT: Who reads the email, and what do they do with the unmatched items? I'd guess the ops leads and finance chase each unmatched item. Is that right?

USER: Ops leads and finance, yes. I don't know what they do after that.

AGENT: I'll record "ops leads and finance follow up on unmatched items" and mark the detail as an open item.

AGENT: Next, the rules. I'd suggest this one: "the payments total and the bank receipts total must agree, or every difference has a named owner." Is that right, and who signs off the list?

USER: I don't know.

AGENT: I'll record the rule as a proposal and the sign-off as an open item for the program team.

AGENT: How long does it take now, and how often? I'd guess about 45 minutes each morning, every working day. Is that right?

USER: About 45 minutes, every morning.

AGENT: Good. Do you have a recent real case where the wrong columns were pasted? If so, what happened, and how was it fixed?

USER: It errors. I don't know the details.

AGENT: I'll record "wrong column order causes an error; details unknown" as an open item.

AGENT: One more check on the files. You have three exports: payments, bank receipts and policy movements. Which of these does the match use, and which is only context? I'd guess payments and bank receipts are matched, and the policy movements file is only context. Is that right?

USER: Payments vs bank receipts is the main one. I don't know what the policy movements file is for.

AGENT: Noted. Policy movements is an open item, and I'll leave it out of the first run.

AGENT: Looking at the samples now. There are three input samples:
- payments_export.csv: input sample, rows dated 2026-12-11. It has a report title on row 1 and the header on row 2.
- bank_receipts_export.csv: input sample, rows dated 2026-12-11.
- policy_movements_export.csv: input sample, effective dates from 2026-12-01.

I don't see any past completed email tables. The build team wants two or three completed real examples. Do you have a past emailed table I could check against, masked is fine?

USER: I don't know.

AGENT: I'll record "more completed examples wanted" as an open item.

AGENT: Here is the read-back of decisions so far, before I write the Case Card:
1. The objective is the sentence you confirmed.
2. The painful step is the manual copy-paste into Excel, with column-order errors.
3. The output is an unmatched-items table emailed to eight people.
4. The match is payments against bank receipts, by policy number, comparing the amount.
5. Policy movements is out of the first run until you say what it is for.
6. Customer names are personal data, so masked files only.

Anything wrong or missing before I write the Case Card?

USER: That's right.

AGENT: Here is the Case Card.

**Case title:** Morning payments-to-bank reconciliation email

**Owner / team:** Unknown, open item. (Operations team, financial services.)

**Objective:** Each morning, reconcile the day's payments export against bank receipts by policy number and amount, and email the unmatched items (about 20 to 50 rows) to eight people in ops and finance.

**Today:**
1. Download three CSV exports by hand from the admin system web screen, about 08:30 each morning.
2. Copy policy number, amount, date and status into an Excel workbook.
3. Run three macros written by a former colleague: de-duplicate, VLOOKUP match, format.
4. Reconcile and format the unmatched items as a table.
5. Paste the table into an email to eight people.
Painful step: steps 2 and 5, including column-order errors. About 45 minutes, every morning.

**Inputs:**
- Payments export: admin system, daily, by hand, 2,000 to 5,000 rows (persona). Contains customer names (personal data).
- Bank receipts export: daily, by hand, similar volume.
- Policy movements export: daily, by hand. Role unknown (open item).

**Output:** Unmatched-items table, about 20 to 50 rows, emailed to eight ops leads and finance staff, who follow up on each item.

**Rules and checks:** Totals should agree, or each difference has a named owner (proposed). Sign-off: unknown, open item.

**When things go wrong:** Columns pasted in the wrong order cause an error. The user could not give details of a recent case (open item).

**Evidence supplied:**
- payments_export.csv: input sample, rows dated 2026-12-11.
- bank_receipts_export.csv: input sample, rows dated 2026-12-11.
- policy_movements_export.csv: input sample, effective dates from 2026-12-01.
- No completed past email tables supplied.

**Gap register:**

| Gap | Type | Rank | Question that would close it | Status |
|---|---|---|---|---|
| Who signs off, and what rule must hold | Missing | Shaping | Who approves the unmatched list? | Open |
| Role of policy movements file | Assumed | Shaping | What does this file change in the match? | Open |
| Match key and amount rule | Assumed | Blocking | Policy number as key, amount compared? | Answered (proposed, user accepted) |
| What the dedupe macro removes | Too vague | Shaping | Exact duplicate rows, or duplicate policy numbers? | Open |
| Completed past examples | Missing | Noted | Can you share a past emailed table, masked? | Open |
| Volume: samples are about 40 rows, real files 2,000 to 5,000 | Assumed | Shaping | Can a full-size file be tested? | Open |

**Decisions:**
- Objective confirmed.
- Painful step confirmed: the copy-paste, and column-order errors.
- Match by policy number, compare amount.
- Policy movements left out of the first run.
- Masked files only.

**Proposed build:** Level L2, Skill (Copilot Chat), for a first version. Reason: a person runs the same multi-step method on files they upload each morning, and it produces a file and a table. Case type: consolidation-reconciliation. Alternative (offered): Power Query refresh in Excel. Note: the three files do not share one shape, so Power Query is weaker here. The email delivery could later be a standard-connector flow.

**Manual steps that stay manual:** the three downloads from the admin system (no API and no scheduled export, so this cannot be automated here), uploading the files, and sending the email.

**Fit check:** Partly fits. Parked: pulling the exports from the admin system directly, because it needs a core-system connection. Licence: standard, nothing extra needed for the skill or a standard-connector email flow. Personal data present in inputs, program team to confirm.

**Success measure:** Baseline: about 45 minutes each morning. Target (proposed, user to confirm): no copy-paste; the team reviews only the exceptions.

**Open items:**
- Sign-off and approval owner (user: unknown).
- Role of policy movements file (user: unknown).
- Dedupe rule (user: macro details unknown).
- Past completed examples (user: none).
- Recent column-order error details (user: unknown).
- Follow-up after the list is sent (user: unknown).
- Personal data in inputs: program team to confirm.
- Volume at full size: untested.
- Owner / team (user name and team not given).

Would you like me to test the match now on your masked sample files? That uses a second skill, excel-consolidate-reconcile, which combines the files and reconciles them. Yes or no?

USER: Yes.

---

[skill loaded: excel-consolidate-reconcile]

AGENT: Before I start, note that this skill covers the combine, keep-only-these-columns, reconcile and table steps. It does not run your macros. The script's checks do the matching instead, so the macro logic is not reproduced here. I've checked the three files' headers. Here is what I see:
- payments_export.csv: header on row 2, 6 columns. Row 1 is a report title. It flags "Customer Name" as possible personal data.
- bank_receipts_export.csv: header on row 1, 4 columns.
- policy_movements_export.csv: header on row 1, 5 columns.

Please confirm the goal: a single table of payments with a check against bank receipts. Is that right?

USER: Yes.

AGENT: Which columns should we keep from the payments file? I'd suggest Policy No, Payment Amount, Payment Date and Status, and leave out Customer Name. Customer Name is not needed for the match. Is that right?

USER: Yes.

AGENT: Which is the key? I'd suggest Policy No, because it appears in both payments and bank receipts. Bank receipts calls it Policy Number. Is that right?

USER: Yes.

AGENT: Which is the amount to compare? I'd suggest Payment Amount in payments and Amt Received in bank receipts. Is that right?

USER: Yes.

AGENT: Which file is the control to reconcile against? I'd suggest bank_receipts_export.csv, because the email is about payments that the bank should show. Is that right?

USER: Yes, bank receipts is the control.

AGENT: Tolerance: I'd suggest 0.01, which counts only rounding differences as a match. Is that right?

USER: I don't know.

AGENT: I'll use the suggested 0.01.

AGENT: Here is the header mapping. Please confirm or correct it:

| Field | Candidate headers, in order |
|---|---|
| Policy ID | Policy No, then Policy Number |
| Amount | Payment Amount, then Amt Received |
| Payment Date | Payment Date, then Value Date |
| Status | Status |
| Control: Policy ID | Policy Number, then Policy No |
| Control: Amount | Amt Received |

USER: Yes.

AGENT: Before I run it, here is the setup in four lines. Files: payments_export.csv against bank_receipts_export.csv. Columns kept: Policy ID, Amount, Payment Date, Status. Key: Policy ID. Amount: Amount, with a tolerance of 0.01. Control: bank receipts. Anything wrong before I run it?

USER: No.

[script run: python consolidate.py payments_export.csv --mapping out\case1\map.json --key "Policy ID" --amount "Amount" --control bank_receipts_export.csv --tol 0.01 --out out\case1\consolidated_reconciliation.xlsx]

Script output (run.txt):
- Combined 37 rows from 1 file/sheet.
- ASSUMED (fallback header used): 0. MISSING: 0.
- Totals differ by -2,163.33. 33 keys matched, 7 break(s) to review.

AGENT: Here is what the run did.

1. **What was combined:** 37 payment rows from one file. Nothing was skipped or removed. Policy movements was not in this run.
2. **Assumed and missing headers:** None. Every header was found by a listed name.
3. **Totals:**
   - Payments: 37,643.00 (37 rows)
   - Bank receipts (control): 39,806.33 (38 rows)
   - Difference: -2,163.33 (payments minus control), with tolerance 0.01
4. **Row matches:**
   - 33 policy numbers matched, and their amounts agree.
   - 2 policy numbers matched, but the amounts differ. Both are exactly 10.00 lower in payments than in bank receipts.
   - 2 are only in payments, totalling 1,308.74.
   - 3 are only in bank receipts, totalling 3,452.07.
   The two only-in-payments rows and the three only-in-bank-receipts rows are the largest breaks by amount. I've left the policy numbers out of this chat. Please look them up in the Breaks sheet by their row position.
5. **Unit warning:** None. Nothing was converted.
6. **What this does not show:** It does not show that either file is correct, that nothing is missing from both files, or that a matching policy number is the same transaction. It only shows how the files agree on the key and amount. Also, the sample has about 40 rows, not the 2,000 to 5,000 your real files have. The run has not been tested at full size.

The output workbook has these sheets: Email Summary, Combined, Reconciliation, Breaks, Mapping and Notes. The file is saved at out\case1\consolidated_reconciliation.xlsx in this test. In your real setup it would go to OneDrive.

Both amount differences are exactly 10.00. Shall I list what you could check, such as a keying difference? Yes or no?

USER: I don't know what that means. Can you just give me the email?

AGENT: Yes. Here is a draft. Edit it before you send anything; I haven't sent anything.

"Draft, for you to edit: Today the payments file has 37 rows and the bank receipts file has 38. 33 match on policy number and amount. 7 need a look: 2 amounts differ by 10.00, 2 payments have no bank receipt, and 3 bank receipts have no payment. The table below lists them. Totals differ by 2,163.33."

The table is on the Email Summary sheet. Select it, copy, and paste it into Outlook below this text.

AGENT: One more option. Your routine repeats every day. If the files arrive in the same shape each day, Power Query can combine them and refresh with one click. Your three files don't share a shape, so it fits less well here. I can't check the current Power Query menu names, because I can't browse Microsoft Learn in this test, so please check them in your Excel version. For a recommendation between the two, pp-advisor is the right skill. If you want sending the email on a schedule, flow-guide can build that using standard connectors. I'd suggest picking one of those next.

USER: Let's stop here for today.

AGENT: Here is the feedback form for this session: [FEEDBACK FORM LINK]

---

## Proxy notes

**Unclear or contradictory in the skills:**
1. ops-case-intake Step 2 lists "pulling data from a core system" as a park condition, but the case is a manual download from a web screen. The skill does not say whether manual exports count as a fit. I treated them as a fit with the download step kept manual.
2. ops-case-intake Data care says never repeat policy numbers, but excel-consolidate-reconcile Step 5 asks for "the 3-5 biggest breaks by key". The two conflict. I withheld keys and reported breaks by row position and amount.
3. The persona's key is "policy no. + amount", but the script takes one `--key`. I used policy number as the key and amount as a comparison, which produces "Amount differs" status. Composite keys are not supported, and I did not improvise one.
4. excel-consolidate-reconcile says files are saved to the user's OneDrive. In this test I saved to out\case1\.
5. The Case Card format has no field for "who receives the output", so I used Output for that.
6. ops-case-intake Step 3 asks for 2 to 3 completed examples, but the sample set has none. I recorded this as an open item.
7. The consolidate skill's macro note says ask what the macro does if it matters. I asked about the dedupe rule, and the answer was "I don't know". Macro logic is not reproduced.

**Things the agent said that could not be grounded in the skill files:**
1. "Each morning the team..." restatement and the 45-minute baseline came from the persona facts, not a skill recipe.
2. The Power Query note ("refresh with one click") is from the skill's outline. The exact menu names are not verified, and I said so.
3. The Outlook paste step is general wording. The skill references Create HTML table and Send an email (V2) for flows, but this test did not build one.
4. The claim that column-order errors are fixed by matching headers by name is my inference from the script. It is not tested on a wrong-order file.

**Improvised:**
- The mapping JSON, including the `_control` section, was written by hand from the skill's example format.
- Breaks were summarised from the Breaks sheet, read with openpyxl. The skill does not specify how the agent should read the workbook.
- Policy movements was left out of the run, because the persona did not say what it is for.
- The volume caveat (40 sample rows against 2,000 to 5,000 real rows) is my addition.

**Not covered by the skills:** How to handle the macro logic directly, how to handle a wrong-order paste by a user, and how the morning run should be triggered.
