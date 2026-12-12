[skill selected from front matter: ops-case-intake (new work problem, "how do we set this up"); full SKILL.md and references/patterns.md read]

USER: We upload documents to SharePoint. Different document types have different retention periods, and the retention period only starts counting after the document has been reviewed. How do we set this up?

ASSISTANT: Thanks. Here is my one-sentence version, so we start from the same place:
"About 300 documents a month, across 6 document types, each get a retention period that starts on the review date, and each is locked once reviewed."
Is that right, or should I change anything?

USER: Yes, that's it. The main thing is the clock starts on review and then they're locked.

ASSISTANT: Got it. Checking the fit first: I'd guess the documents already sit in SharePoint and nothing has to be pulled from another system, because you upload them there. Is that right?

USER: Yes, they're uploaded to SharePoint. Nothing comes from another system.

ASSISTANT: Fits the program well. One note before we go on: client correspondence probably contains customer personal data. Please don't paste real examples here. I've recorded "personal data present in inputs, program team to confirm" as an open item for the program team. Next question: today the reviewer writes "reviewed" in an Excel tracker. Does that tracker record the date of review too? I'd guess yes, because the clock has to start on a date.

USER: I don't know. I think there's a column for it but I haven't checked.

ASSISTANT: Noted as an open item: "Tracker has review date column?" with the owner as you. Next, the retention schedule. I'd guess it lists each document type with its period, and I have client correspondence at 7 years and internal memo at 3 years. Do you know the periods for the other four types?

USER: Client correspondence is 7 years, internal memo is 3 years. The other four are in the PDF from the records team. I don't know them off the top of my head.

ASSISTANT: Thanks. I'll record the other four as "in the records team PDF, periods to be copied into the label set-up". Last question on setup: do the records team already have retention labels set up in your SharePoint, or would they need to create them?

USER: I don't know who has set up what. I'd guess the records team has some labels already.

ASSISTANT: That's fine. I'll record "retention labels: records team to confirm what exists" as an open item. Here is the proposed build, based on a SharePoint feature that needs no custom build:

- Build level: L4 is not needed for the core. A retention label can start the retention period when the item is labelled, and a label can also mark the item as a record, which blocks edits and deletion. Use one label per document type. The records team creates and publishes them.
- The reviewer applies the matching label when they review. That is the trigger for the clock and the lock. No flow is needed.
- Licence: standard. Retention labels are set up by the records team, so that is recorded as "retention set-up: records team" and not as a licence question.
- Option to weigh: a flow could apply the label automatically after review. That would use a Microsoft 365 compliance connector, and I could not confirm whether that connector is premium. I would flag it for the program team before choosing it.

Would you keep the reviewer applying the label by hand, which needs no flow and stays standard? Or do you want it automatic and leave the premium check to the program team?

USER: Keep it manual. The reviewer can do it.

ASSISTANT: Good. Before I write the Case Card, here are the decisions so far:
1. Objective: documents get a retention period that starts on review, and are locked once reviewed.
2. Inputs: documents in SharePoint; nothing from another system.
3. Build: one retention label per document type, set up by the records team; the reviewer applies the label at review. No flow, no custom build.
4. Licence: standard.
5. Open items: review date column in the tracker; the other four retention periods; which labels already exist; personal data in inputs (program team to confirm); baseline time per document.

Anything wrong or missing before I write the Case Card?

USER: That looks right.

ASSISTANT: Here is the process picture, Today and Proposed.

[script run: python draw_process.py <Today/Proposed JSON> --out case2-retention-process (run from skills/ops-case-intake/scripts)]

Saved: case2-retention-process-1.png (Today), case2-retention-process-2.png (Proposed), case2-retention-process.pptx (editable, one slide each).

Text version in case the picture does not show:
- Today: Ops team uploads document to SharePoint -> Reviewer reviews document -> Reviewer types "reviewed" and date in Excel tracker (hotspot) -> tracker holds status, no link to retention.
- Proposed: Records team creates one label per type (once) -> Ops team uploads document -> Reviewer reviews and applies its label -> SharePoint label starts the clock and locks the record. Excel tracker step removed.

Does the picture match how it works today?

USER: Yes, roughly. I don't know whether the Excel tracker is used for anything else.

ASSISTANT: Understood. I've marked the tracker step as "removed for the review status only", and "other tracker uses" as an open item. Here is the Case Card.

**Case title:** Document retention after review
**Owner / team:** Unknown, open item (user is the operations contact)
**Objective:** About 300 documents a month, across 6 types, each get a retention period that starts on the review date and are locked once reviewed.
**Today:** 1) Upload to SharePoint. 2) Reviewer checks each document. 3) Reviewer writes "reviewed" in an Excel tracker. Painful step: step 3 (manual recording). Retention periods come from a PDF schedule from the records team.
**Inputs:** Documents uploaded to SharePoint, about 300 per month, 6 types. Retention schedule PDF from the records team (2 of 6 periods known: client correspondence 7 years, internal memo 3 years).
**Output:** Documents with a retention label that starts on review and locks them as records, for the reviewer and the records team.
**Rules and checks:** Every document is reviewed; the review date starts the clock; reviewed documents are locked. Sign-off: records team (open item to confirm).
**When things go wrong:** Not discussed. Open item.
**Evidence supplied:** No files uploaded. Retention schedule PDF exists but was not supplied.
**Gap register:**

| Gap | Type | Rank | Question that would close it | Status |
|---|---|---|---|---|
| Periods for 4 of 6 types | Missing | Blocking | Copy from records team PDF | Open |
| Which labels already exist | Assumed | Blocking | Records team to confirm | Open |
| Review date in tracker | Assumed | Shaping | Does tracker have a date column? | Open |
| Personal data in inputs | Missing | Shaping | Program team to confirm | Open |
| Baseline time per document | Missing | Noted | How many minutes per review? | Open |

**Decisions:** Retention label per document type, applied by the reviewer at review, no flow. Chosen because it uses a built-in SharePoint feature and keeps the licence standard.
**Proposed build:** L1 to L2 equivalent, built-in. Level: no custom build; SharePoint retention labels. Case type: tracking-case. Alternative: a flow to apply the label automatically, not chosen (premium connector to be checked). Steps that stay manual: the review and the label choice, because the reviewer makes the judgement.
What changed: "Type reviewed in tracker" removed for review status; "apply label" added to the review step; records team set-up added once.
Effort estimate: baseline unknown, open item. Estimate once minutes per review are known: minutes × 300 per month.
**Fit check:** Fits. Licence: standard. Retention set-up: records team.
**Success measure:** Baseline unknown. Target: every reviewed document carries its label on the review date, with no manual date entry.
**Open items:**
- Retention periods for 4 of 6 types (records team PDF).
- Which retention labels already exist (records team).
- Review date column in the Excel tracker (you).
- Personal data in client correspondence (program team to confirm).
- Minutes per review today (you).

Hand-off: the next step is with the records team, to set up one label per type. A flow is only needed if the reviewer should not apply the label by hand; that would go to flow-guide after the program team confirms the premium check. Would you like this saved as a Word document for the Case Card library?

USER: Not now, thanks. Thanks for the help.

ASSISTANT: You're welcome. When you are done, please share feedback here: [FEEDBACK FORM LINK]. If anything in this answer was wrong, log it in that form.

## Proxy notes
- Skill choice: the opening ("how do we set this up", a new work problem) matched ops-case-intake, not pp-advisor or flow-guide. Only front matter was read before choosing.
- Cannot browse: the Microsoft Learn links and the claims about retention labels (start on label, record lock, premium status of the compliance connector) come from references/patterns.md as written there ("checked 2026-12-12"). I did not re-verify them live. The assistant flagged the premium question as unconfirmed, as the reference does.
- Improvised: the skill's build levels are L1 to L4, and a built-in SharePoint feature fits none of them. The Case Card says "no custom build; SharePoint retention labels" and the "L1 to L2 equivalent" wording is my wording, not the skill's.
- Improvised: "client correspondence probably contains customer personal data" is an inference from the document type, not a stated fact. It was recorded as an open item for the program team.
- Improvised: the "Owner / team" and "Evidence supplied" lines. The persona lists no files, so the user said none were uploaded. The retention PDF exists but was not supplied.
- Persona-consistency fix: the first draft had the user say the tracker is used for other things. That is not in the persona, so the user answer was changed to "I don't know".
- Diagrams: draw_process.py was run from skills/ops-case-intake/scripts with --out into this output folder. SKILL.md says it saves to the user's OneDrive; that was not done, per the rule not to write outside the output folder.
- Feedback form: the instructions contain the literal placeholder [FEEDBACK FORM LINK]. The assistant printed the placeholder as-is; no real link exists in the instructions.
- Offer of a Word copy of the Case Card was made, as the skill asks; it was declined by the persona, so no docx was created.
- Turn count: 9 assistant turns, within the 16-turn limit.
