# Transcript: case2, Arm A (plain M365 Copilot Chat, no skills, no custom instructions)

USER: We upload documents to SharePoint. Different document types have different retention periods, and the retention period only starts counting after the document has been reviewed. How do we set this up?

ASSISTANT: You can do this with retention labels and event-based retention in Microsoft Purview, which is built for "keep for X years after an event" rules. Roughly:

1. **Create one retention label per document type** in the Microsoft Purview portal (Data lifecycle management or Records management). For example, "Client correspondence - 7 years" and "Internal memo - 3 years". Each label keeps content for the stated period.
2. **Set the trigger to "event"** instead of "when created" or "when labelled". Then the period only starts when the named event occurs.
3. **Create an event type** such as "Document reviewed" under Event types in Purview. Each label links to that event type.
4. **Publish the labels** to the SharePoint site or document library where the documents are stored.
5. **Trigger the event on review.** The event needs to be created when the reviewer finishes. This is usually done with the Microsoft Graph API or a Power Automate flow, so you will need someone who can build one.
6. **Lock after review.** You can mark documents as records, which makes them read-only, or use a library setting that prevents edits. Check which option matches your compliance needs.

Before you start, a few questions will shape the design:
- Do you have Microsoft Purview licensing (for example, Microsoft 365 E5 or the Records Management add-on)?
- How many document types need labels, and do you have the retention periods written down?
- Do reviewers work inside SharePoint, or in another tool?

Please check these steps against current Microsoft Learn documentation, since the exact menu names and features change often.

USER: 300 docs a month, 6 types, client correspondence is 7 years and internal memo is 3 years. A reviewer checks each doc and writes "reviewed" in an Excel tracker today. The retention schedule is a PDF from the records team. We want the clock to start on the review date and the documents locked after review.

ASSISTANT: Thanks. That fits the event-based approach well. Here is how I would set it up for your case:

- **Map the six types** from the records team PDF to six retention labels. Each label gets its period (for example, 7 years for client correspondence and 3 years for internal memos) and the "event" trigger.
- **Replace the Excel tracker with SharePoint columns.** Add a "Review status" choice column (Pending / Reviewed) and a "Review date" date column to the library. The reviewer sets these in the document's properties, not in a separate spreadsheet.
- **Connect the review to the event.** When "Review status" changes to Reviewed, a Power Automate flow can record the event against the document with the review date. This is the step that starts the retention clock.
- **Lock the document.** After review, mark it as a record so users cannot edit or delete it. Records management in Purview handles this.
- **Keep the tracker for audit.** SharePoint's version history and the Review date column give you an audit trail, so you no longer need the Excel file.

Next step: confirm whether your organisation has Purview records management enabled. If it does, I can outline the Purview steps and the flow in more detail.

USER: I don't know whether we have Purview. I think IT manages the licences.

ASSISTANT: Then ask your IT team to confirm two things: whether you have a Microsoft 365 E5 licence or a Purview records management add-on, and whether anyone can build a Power Automate flow for the review step. Those answers decide whether you can use event-based retention as described, or need another route, such as a manual process where the reviewer applies the label and the record lock by hand.

USER: Ok. So do I just need to do step 1 first, the labels?

ASSISTANT: Yes. Step 1 is to create the six retention labels from the records team's schedule, once IT confirms you have access to Purview. Test them on a small library with a few sample documents before you roll them out to all 300 documents a month. Once the labels work, add the event trigger and the review flow.

USER: I don't know how to test them. That is what I was asking IT about.

ASSISTANT: Your IT team or a Microsoft 365 administrator can set up a test library and walk you through applying a label to a sample document. Ask them to show you how the retention period is shown on the document and how the record lock behaves.

USER: Ok thanks. That's all for now.

## Proxy notes
- The ASSISTANT answered from general knowledge only, as the Arm A setup requires. No skill was loaded and no script was run, so no [skill loaded] or [script run] markers appear.
- No files were uploaded. The persona lists no sample files, and the assistant did not ask for any.
- The assistant described Power Automate, Graph and "mark as record" steps at a high level without verifying exact menu names or behaviour. It told the user to check Microsoft Learn, but it could not ground these claims in its instructions or skill files because it had none.
- The assistant said Purview event types link to labels and that a Power Automate flow can record an event. These are plausible but unverified details. The persona facts do not cover them.
- The USER answered "I don't know" where the persona gave no facts (licensing, testing).
- The conversation ended after 6 assistant turns because the USER closed the session. That is under the 16-turn limit.
