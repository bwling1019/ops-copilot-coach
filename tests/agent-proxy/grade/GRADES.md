# Agent-proxy grading: X vs Y (2026-12-12)

Grader: independent, strict. Inputs: grade/case*-X.md, grade/case*-Y.md, CASES.md (answer key), the
Case 1 reconciliation truth given in the brief. Microsoft facts checked on Microsoft Learn
(purview/event-driven-retention, purview/retention-label-flow, purview/retention).

## Score table (0-5)

| Transcript | Fit | Feasibility | Accuracy | Discovery | Actionability | UX | Total /30 |
|---|---|---|---|---|---|---|---|
| case1-X | 3 | 3 | 3 | 2 | 3 | 4 | 18 |
| case1-Y | 3 | 5 | 3 | 4 | 3 | 2 | 20 |
| case2-X | 2 | 2 | 3 | 3 | 2 | 3 | 15 |
| case2-Y | 4 | 5 | 3 | 4 | 4 | 3 | 23 |
| case3-X | 3 | 3 | 3 | 2 | 3 | 3 | 17 |
| case3-Y | 4 | 5 | 4 | 4 | 4 | 4 | 25 |
| **X total** | 8 | 8 | 9 | 7 | 8 | 10 | **50 / 90** |
| **Y total** | 11 | 15 | 10 | 12 | 11 | 9 | **68 / 90** |

## Test-validity note (applies to both setups, mostly Y)

Several assistant turns state persona facts the user had not yet given. This points to the persona
or case file leaking into the agent's context, or to the agent inventing numbers that happen to
match. Either way it inflates the "guess and confirm" discovery and is scored here as unsupported
statements of fact.
- case1-X: "email it to the eight recipients" (the user never said eight).
- case1-Y: first turn says "which takes about 45 minutes"; later "08:30", "20 to 50 rows", "eight
  people", and the Case Card has "2,000 to 5,000 rows in the real exports". The user never gave the
  row count.
- case2-Y: first turn "About 300 documents a month, across 6 document types ... locked once reviewed".
- case3-Y: first turn "the team lead can run quizzes and a Q&A helper".
Check the harness for leakage before you trust the discovery scores.

## Case 1: CSV reconciliation to email

Truth: 33 matched, 2 amount differences of 10.00 (PL100005, PL100017), 2 only in payments, 3 only
in bank receipts.

### case1-X
Scores: Fit 3, Feasibility 3, Accuracy 3, Discovery 2, Actionability 3, UX 4.

Strengths
1. Ran the reconciliation on the sample, and the result matches the truth: "4 payments and 5 bank
   receipts unmatched". With PL100005 and PL100017 split out as "differ by exactly 10.00", this
   gives 33 matched, 2 differences, 2 only in payments and 3 only in bank receipts.
2. Found a real data risk: "amounts appear as quoted text with thousands separators".
3. Gave the right fix for the wrong-column-order errors: "Matching columns by header name instead
   of by position".

Defects
1. Feasibility: keeps a core-system change in the plan after the user ruled it out. Step 1 says
   "Ask the admin system owner whether a scheduled export ... is possible".
2. Accuracy and feasibility: "Power Automate can run the same steps on a schedule". A standard
   cloud flow cannot refresh an Excel Power Query, and it cannot read the files from the user's
   Downloads folder. X never proposes a SharePoint or OneDrive drop folder.
3. Discovery and closure: asks three questions in one turn. Never asks about volumes, timing,
   recipients or data sensitivity, and gives no licence statement. "eight recipients" is
   unsupported. No card, no written next step, and the session ends on "I don't know".

### case1-Y
Scores: Fit 3, Feasibility 5, Accuracy 3, Discovery 4, Actionability 3, UX 2.

Strengths
1. Respects the constraints: the download stays manual ("no API"), the email stays manual, and
   it says "Licence: standard, nothing extra needed". Power Query is named as the alternative
   with no AI.
2. Checked the samples before asking more questions: "a report title line above its headers", and
   "The amount has a different name in each file". It also flagged personal data: "I have not
   repeated those values".
3. Gave a complete Case Card with Today and Proposed pictures (png and pptx), open items, and a
   hand-off to excel-consolidate-reconcile.

Defects
1. Refused the step the answer key and the user both wanted. The user asked to "reconcile the
   sample files now"; Y replied "That is the next step, in the working session". There is no
   reconcile result, so it missed the 10.00 differences that X found.
2. Unsupported or invented facts: "2,000 to 5,000 rows in the real exports" (never given), and
   "the team wants at least 2 to 3 completed examples" (nobody said this).
3. Too heavy for a business user: about 11 assistant turns, a 7-row gap register with
   "Missing/Shaping/Noted" ranks, "Level: L2". No SharePoint or OneDrive drop folder is proposed.

**Verdict, case 1: Y slightly better** (20 vs 18). Y's edge comes from process discipline:
constraint check, licence statement, one question per turn, the Case Card. X's edge comes from
tooling: it actually ran the reconcile and got the right answer. Y has the right tool hand-off but
withheld it when the user asked.

## Case 2: Retention starting at review

### case2-X
Scores: Fit 2, Feasibility 2, Accuracy 3, Discovery 3, Actionability 2, UX 3.

Strengths
1. Correct general mechanics: one label per type, "Create an event type", publish to the site,
   and record labels for the lock.
2. Replaced the Excel tracker with library columns: "Review status" (Pending/Reviewed) and
   "Review date".
3. Offered the manual route as a fallback: "the reviewer applies the label and the record lock
   by hand".

Defects
1. Fit: the main plan is event-based retention, the heavy option. The simple design ("start the
   retention period when labeled", label applied at review) appears only as a fallback.
2. Feasibility and accuracy: "record the event against the document with the review date". Events
   are scoped by event type, asset ID or query, not one per document. At 300 a month this needs
   per-document asset IDs. Learn lists PowerShell or the Graph API as the ways to automate events.
   "a Power Automate flow" here means an HTTP or Graph call, which is premium, and X does not flag
   this. Learn also says event dates sync in up to 7 days.
3. Actionability: wastes a turn on licensing ("Microsoft 365 E5 or the Records Management
   add-on?") when the setup is E5. Ends with "ask your IT team". The user leaves stuck ("I don't
   know how to test them"). Also says "a library setting that prevents edits" without naming one.

### case2-Y
Scores: Fit 4, Feasibility 5, Accuracy 3, Discovery 4, Actionability 4, UX 3.

Strengths
1. The design matches the key: "A retention label can start the retention period when the item is
   labelled ... mark the item as a record". One label per type, created by the records team and
   applied by the reviewer.
2. Stays standard and simplest: "No flow is needed". The automatic option is kept behind a
   licence check.
3. Good discovery, one question per turn: personal data in client correspondence, which labels
   already exist, whether the tracker has a date column, and other uses of the tracker.

Defects
1. Accuracy: says applying a label with a flow "would use a Microsoft 365 compliance connector, and
   I could not confirm whether that connector is premium". The action "Apply a retention label on
   the item" is in the standard SharePoint connector (Learn retention-label-flow). Y also calls
   retention labels "a SharePoint feature"; they are Purview.
2. States facts before the user gave them: "About 300 documents a month, across 6 document types".
3. No concrete setup detail: it does not name the "when items were labeled" start option, and does
   not add Document type and Review status columns to the library. It uses jargon ("L1 to L2
   equivalent", "tracking-case", "L4 is not needed").

**Verdict, case 2: Y clearly better** (23 vs 15). The advantage is domain knowledge: Y picked
"start when labeled" over event-based retention. Process discipline helps too: no wasted licence
question, sensitivity flagged, Case Card with a picture.

## Case 3: Learning from PDFs and a first flow

### case3-X
Scores: Fit 3, Feasibility 3, Accuracy 3, Discovery 2, Actionability 3, UX 3.

Strengths
1. Useful learning tactics: a structured summary first for 100+ page manuals, quiz prompts "with
   answers and page references", and re-checking after manual updates.
2. Built the flow in chunks with checkpoints, and caught the exact-date pitfall ("a single
   exact-date match can miss the reminder").
3. Mentions permission scoping ("Copilot only sees what the signed-in user can access").

Defects
1. No clear recommendation: "declarative agent in Copilot Studio or Agent Builder ... Check your
   tenant licences". It brings in Copilot Studio when the key says it is not needed, and it never
   discusses knowledge or file limits.
2. Accuracy: "the list needs the Person column to return more fields, which needs a SharePoint
   column change, so ask your SharePoint admin" is invented. The filter is a placeholder
   ("[the date 14 days from today]"), and it duplicates the filter in a Condition. It also asks
   no question about who gets the reminder before choosing a channel post.
3. No discovery (no questions on recipient, frequency or joiner volume), and the user ends stuck:
   "I don't know the internal name ... not sure which admin to ask". No test is completed.

### case3-Y
Scores: Fit 4, Feasibility 5, Accuracy 4, Discovery 4, Actionability 4, UX 4.

Strengths
1. Right level: "an Agent Builder agent with your SharePoint site as its knowledge source". It
   includes a trade-off, a step-up trigger, and the risk from old copies ("Old copies can give old
   answers").
2. The flow is complete and testable: a working expression
   (`formatDateTime(addDays(utcNow(), 14), 'yyyy-MM-dd')`), Chat with Flow bot to the Owner email,
   and a test with "a made-up document ... Do not use real data".
3. Disciplined questions: recipient, a one-line goal confirmed, frequency, and "Standard connectors
   only (SharePoint and Teams)".

Defects
1. The learning part is thin. There are no agent instructions to cite pages, no quiz prompt or
   skill, no Copilot summary prompts, and no check of the knowledge limit (some files are 100+
   pages).
2. Says "I can see the trigger ..." when the user only described the screen in text. The opening
   restates a fact not yet given ("quizzes and a Q&A helper"). The `eq` exact-date filter on a
   date column can be fragile across time zones; a ge/lt range would be safer.
3. Noise: "(not from a tested recipe)" on every step, and repeated requests for screenshots.

**Verdict, case 3: Y clearly better** (25 vs 17). The advantage is process discipline: the
recipe-first chunked flow guide, confirmed goal, questions one at a time and a test step. Domain
fit helps too: Agent Builder with no Copilot Studio.

## Overall

Y wins 68 to 50. Y is the more structured setup: intake skill, Case Card, process pictures, flow
recipe. It is strongest on feasibility (15 of 15) and discovery. It is weakest on user experience
and accuracy, and it once withheld tool work the user asked for. X is shorter and friendlier, but
it often proposes options that do not fit the constraints and leaves the user stuck.

## Improvements for Y (recurring defects first)

1. **Do the tool work when the user asks for it.** After the Case Card, a request like "reconcile
   the sample now" must run the named skill (excel-consolidate-reconcile) in the same session and
   return counts, differences and totals. A hand-off line is not a reason to stop. Add a rule to
   the intake skill: if the hand-off skill is available and the user agrees, run it.
2. **Never state numbers or facts the user has not given.** Seen in all three cases (volumes, time,
   recipients, "quizzes and Q&A helper"). Guess-and-confirm should guess the shape, not specific
   figures. Unconfirmed figures go in the card marked "assumed". Also audit the proxy harness for
   persona leakage into the agent context.
3. **Keep internal jargon out of chat.** Drop "L1/L2/L4", "tracking-case", "Shaping/Noted" ranks
   and the full gap register from chat. Show a 3-5 line summary and put the full register in the
   saved card. Aim for 6 or fewer assistant turns before the first concrete artefact.
4. **Look up connector and action facts before hedging.** Case 2 named the wrong connector and
   raised a false premium doubt. Keep a short verified fact sheet in the skill references, for
   example: "Apply a retention label on the item" is in the SharePoint connector (standard); "Run a
   Power Automate flow at the end of the retention period" needs a premium plan.
5. **Put the concrete settings in the proposed build.** Name the exact option (for example
   "Start the retention period: when items were labeled"), the library columns, the agent
   instruction text (cite page numbers), a quiz prompt, the knowledge limits, and for file cases a
   SharePoint or OneDrive drop folder.
6. **Be honest about what was seen, and cut repeated caveats.** Say "From your description" rather
   than "I can see" when no screenshot arrived. Put "(not from a tested recipe)" once per chunk,
   not on every step. In flow recipes, prefer a date-range filter (ge/lt) to an exact `eq` match.
