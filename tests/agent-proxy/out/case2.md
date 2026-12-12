# Case 2 proxy transcript: Document retention after review

Run: Ops Power Platform Coach (proxy). Skill selection by front matter: ops-case-intake (a new work problem, "how do we set this up" for a case). Only one skill was loaded, so no hand-off was needed.

Inputs: opening message and persona facts as supplied by the coordinator. The six retention types and periods are the user's description of the records team PDF, as allowed by the brief. The four types beyond the two in the persona facts are made up and plausible.

Retention schedule as the user describes it (made up): Client correspondence 7 years; Internal memo 3 years; Signed contracts 7 years; Board papers 10 years; Complaint files 6 years; Policy drafts 2 years. Each says the period counts from the date the document was created.

---

[skill loaded: ops-case-intake]

USER: We upload documents to SharePoint. Different document types have different retention periods, and the retention period only starts counting after the document has been reviewed. How do we set this up?

AGENT: That is a clear problem. Here is my one-sentence version, to confirm before we go on: "Each month about 300 documents uploaded to SharePoint get a reviewer check, and each document type keeps for its own retention period, counted from the review date, with the document locked after review." Is that right, or what would you change? If you have the retention schedule, the tracker, or a finished example, you can describe them now or send them later.

USER: Yes, that's it. The clock starts on the review date, and the document is locked after review.

AGENT: Confirmed. Next, a fit check. I'd guess the documents are uploaded by hand into one SharePoint library, not pulled from another system, because that is the usual pattern. Is that right?

USER: Yes. People upload by hand to one library. Nothing comes from a core system.

AGENT: That fits the program: SharePoint and a reviewer are standard. Next, the pain point. The reviewer writes "reviewed" in an Excel tracker today. I'd guess the step that hurts most is that tracker, plus working out each document's retention period by hand. Is that the painful step?

USER: Yes, the tracker, and nobody remembers the periods. I don't know how many minutes it takes though.

AGENT: I'll record the time per document as an open item. Next, the retention schedule. You mentioned it is a PDF. Can you describe the six document types, their periods, and what each period counts from? A description in words is fine.

USER: Six types. Client correspondence 7 years. Internal memo 3 years. Signed contracts 7 years. Board papers 10 years. Complaint files 6 years. Policy drafts 2 years. The PDF says every period counts from the date the document was created, not from review.

AGENT: This is a conflict. The schedule counts from creation, and your team wants the review date. I'll show both on the Case Card. Which one governs the build? I'd guess the records team decides this, because retention periods are their rule. Is that right?

USER: I don't know who decides. I'd guess the records team.

AGENT: Then I'll record it as a conflicting gap, with the records team as the owner, and I won't design the clock until they confirm the start point. Next, "locked after review." I'd guess you mean nobody can edit or delete the document after review, except the records team. Is that right?

USER: Yes, nobody should edit it after review. I don't know what the technical setting is called.

AGENT: I won't name a setting, because I can't check how it works in your tenant. I'll record the lock rule as an open item for the records team and the build team. Next, when things go wrong. I'd guess the risky cases are a document uploaded with no type, or a review done late. Is that right, and do you have a recent real example?

USER: Yes, sometimes people leave the type blank. I don't know what happens then. I have no real example to hand.

AGENT: Recorded as an open item. Next, volume. I'd suggest about 300 documents a month as the volume and the baseline. Is that right?

USER: Yes, about 300 a month.

AGENT: Noted. Next, the examples. The build team needs two or three finished, reviewed examples. Do you have any you could share, with names and numbers masked?

USER: I can get a few reviewed ones with names blanked out. I'll send them later.

AGENT: Recorded as an open item: completed examples wanted, masked is fine. Your examples and the schedule do not include any customer names or account numbers as far as you have described them, so nothing to mask yet.

USER: Right, no personal data in what I've described.

AGENT: Now the proposed build. I'd suggest level L4, a flow with standard SharePoint and Power Automate connectors. The reason: a review event has to update the document in place, and a Copilot skill cannot update a SharePoint file itself. The suggested shape is a review status column and a review date column in the library, a flow that runs when a document is marked reviewed, and retention labels per document type that the records team sets up. I have not checked Microsoft Learn for how retention labels and locking work with a flow, so please treat that detail as unverified (not from a tested recipe). The simpler alternative is no flow: the reviewer picks the label and the lock by hand from a list. That is cheaper to set up but still relies on people remembering. Which do you prefer for now?

USER: I'd like the flow, if it works. I don't want people remembering the periods.

AGENT: Noted. Licence: I can see only standard connectors in this design, so I'll record "Licence: standard" on the Case Card. Retention set-up is for the records team, so I'll record "retention set-up: records team" as an open item.

Before I write the Case Card, here are the decisions so far, in plain words:
1. The core rule: each document type keeps for its own period, counted from the review date, and the document is locked after review.
2. The build is a flow on standard SharePoint connectors, because a review must update the document in place.
3. The retention periods and start point come from the records team. The schedule says "from created", which conflicts with your wish, so the clock is not designed until they confirm.
4. Open items: lock rule, retention label set-up, blank document types, time per document, and examples.

Anything wrong or missing before I write the Case Card?

USER: That's right. The review date is the whole point, so please make sure it's shown as the wish.

AGENT: It is. The review date is recorded as your stated wish, and the conflict stays open until the records team confirms. Here is the Case Card.

---

**Case Card: Document retention clock after review**

**Case title:** Document retention clock after review

**Owner / team:** Unknown (open item)

**Objective:** Each month about 300 documents uploaded to a SharePoint library get a reviewer check. Each document type keeps for its own retention period, counted from the review date, and the document is locked after review.

**Today:**
1. Staff upload documents by hand to one SharePoint library.
2. The reviewer checks each document.
3. The reviewer writes "reviewed" in an Excel tracker. (Painful step.)
4. The retention period is worked out by hand for each type. Nobody remembers the periods.
5. Locking after review: how it is done today is unknown (open item).

**Inputs:** Documents uploaded by hand to one SharePoint library, about 300 a month, six document types. The records team retention schedule (PDF) is described by the user: six types, each counted from the date created.

**Output:** Each document with its type, review date and retention clock, replacing the tracker. For the reviewer and the records team. Who else reads it: unknown (open item).

**Rules and checks:** Each document has a type. The retention period counts from the agreed start date. Reviewed documents are locked. Sign-off on retention rules: records team (to confirm).

**When things go wrong:**
- Blank document type: the user says it happens; handling unknown (open item).
- Late review: not described (open item).
- No real example was supplied yet.

**Evidence supplied:**
- No files supplied yet. The user described the retention schedule in words: background, currency unknown.
- Completed examples: promised later, masked (not received).

**Gap register:**

| Gap | Type | Rank | Question that would close it | Status |
|---|---|---|---|---|
| Start point: schedule says from created, user wants from review | Conflicting | Blocking | Which start point governs? Records team to confirm | Open |
| What "locked after review" must mean | Too vague | Blocking | Records team and build team define the rule | Open |
| Retention labels per type | Missing | Blocking | Records team sets up labels | Open |
| Blank document type | Missing | Shaping | What should happen to untyped uploads? | Open |
| Time per document today | Missing | Noted | Minutes per document, roughly | Open |
| Completed reviewed examples | Missing | Shaping | Send two or three, masked | Open |

**Decisions:**
- Core rule: each type keeps for its own period, counted from the review date, and is locked after review.
- Build: a flow on standard SharePoint connectors. A Copilot skill cannot update the file in place.
- Retention periods and start point come from the records team. The clock is not designed until they confirm.

**Proposed build:** Level L4, flow (Power Automate) with SharePoint. Reason: a review must update the document in place. Case type: tracking-case. Alternative if the flow is not wanted: no flow, reviewer applies label and lock by hand from a list (simpler, relies on memory). Whether a flow can set labels and locks: not checked (no web access). (Not from a tested recipe.)

**Fit check:** Fits. Licence: standard. Retention set-up: records team.

**Success measure:** Baseline: about 300 documents a month; minutes per document unknown. Target: no manual tracker, and periods set without anyone remembering them. Numeric target: to set with the process owner.

**Open items:**
1. Records team: which start point governs (created or review). The user's wish is review.
2. Records team and build team: what "locked after review" means.
3. Records team: set up retention labels per type.
4. User: handling of documents with no type.
5. User: minutes per document today.
6. User: two or three completed reviewed examples, masked.
7. User: owner name for the card.

---

AGENT: The Case Card is written. I can save it as a Word document so you can upload it to the program's Case Card library. Would you like that? When you finish, please also use the feedback form: [FEEDBACK FORM LINK]

USER: Yes, save it as Word. Thanks.

AGENT: I can't create the Word file in this conversation, so I'll note that as the next step in the working session. The Case Card above is what the build team will start from.

---

## Proxy notes

1. Skill hand-off: ops-case-intake has no named next skill in its hand-off, so I did not load a second skill. The Case Card is its final output.
2. Form link: AGENT-INSTRUCTIONS asks the agent to offer "[FEEDBACK FORM LINK]". No URL was supplied, so the literal placeholder was printed. A real agent would need the link configured.
3. Word save: the skill offers to save the Case Card as Word, but the agent has no file tool in this setting. The proxy said so instead of creating a file. This is an improvisation; the skill does not say what to do when saving is not possible.
4. Retention labels and flows: the instructions say retention set-up is for the records team and to record it as an open item. They do not say whether a flow can apply a retention label or lock. The agent could not check Microsoft Learn, and said so, labelling the flow mechanics "(not from a tested recipe)". The skill's "never invent steps" rule means the agent named no menus or settings.
5. "Locked": the skill has no guidance for an ambiguous term like "locked", so the agent asked for a plain description and recorded it as too vague.
6. Start-point conflict: the skill covers conflicting sources (Step 5), and the agent treated the schedule's "from created" as the governing source to confirm, not the user's wish. The user's wish is recorded as stated, with the conflict open.
7. Schedule content: four of the six types and their periods are invented by the proxy, as the brief allowed. The "from created" start point is also invented. Both are labelled as made up.
8. Licence: the skill says to say nothing about licences beyond "Licence: standard" when nothing paid is needed. The agent followed that and did not ask the user about licences.
9. Question count: about 10 questions were asked, within the 10-15 guideline.
10. Owner name: the skill says to use "Unknown" when the name is not known. The persona gave no name, so the card records "Unknown (open item)".
