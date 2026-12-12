# Transcript: case3, Arm A (plain Microsoft 365 Copilot Chat, no custom instructions, no skills)

USER: New joiners have to learn our claims procedures from about 40 PDF manuals on SharePoint, and some of us also want to learn Power Automate. Can Copilot help us learn faster?

ASSISTANT: Yes, Copilot can help on both fronts. Here is how I would approach it.

**1. Learning the claims procedures from the PDFs**
- Copilot Chat in Microsoft 365 can search and summarise files you have access to in SharePoint. If the manuals are on one site, ask Copilot to work from that site or from specific files, for example: "Summarise the claims intake steps in the Claims Procedures manuals."
- For a long manual (100+ pages), ask for a structured summary first (purpose, key steps, deadlines, roles, exceptions), then drill into one section at a time. Summaries of very long files can miss detail, so check anything critical against the original page.
- For a learning path, create a Copilot Notebook or a Pages note per topic, and link the source manuals so answers stay anchored to them.
- A Copilot agent (declarative agent in Copilot Studio or Agent Builder) pointed at the SharePoint site can act as a Q&A helper for new joiners. Check your tenant licences first; agent options depend on your Copilot and Copilot Studio entitlements.
- Quizzes: ask Copilot to create 10 multiple-choice questions with answers and page references from a given section. Ask it to include the source reference so the team lead can verify each one.

**Things to watch**
- Copilot only sees what the signed-in user can access, so check that the site permissions match who should see the manuals.
- Manuals get updated a few times a year. Re-check the summaries and quizzes after each update, or the answers will go stale.
- Keep the source link on every answer so new joiners learn to verify against the official procedure.

Do you want help with the quiz set-up, or with the Power Automate part?

USER: Also, two of us want to build our first flow: a Teams reminder when a document's review date is 14 days away. The list is 'Procedure Register' with columns Title, Owner (person), Review Date (date).

ASSISTANT: Good first flow. Here is a simple way to build it in Power Automate, in chunks so you can check each step.

**Chunk 1: trigger and get the items**
1. Go to make.powerautomate.com, select **Create**, then **Scheduled cloud flow**.
2. Name it "Review date reminder". Set the start date and a repeat of **1 Day** (the flow runs once a day).
3. Select **Create**, then **Add an action**. Search for **SharePoint** and choose **Get items**.
4. Set **Site Address** to your SharePoint site and **List Name** to **Procedure Register**.
5. Under **Show advanced options**, set **Filter Query** to the review date check. For a date exactly 14 days ahead, use the date value in OData form. Example: `Review_x0020_Date eq '[the date 14 days from today]'`. The internal name for a column with spaces is often `Review_x0020_Date`, so confirm it under the list settings if the filter fails.
6. Select **Save**. Tell me what the **Get items** box shows after you save, and I will help with chunk 2.

USER: Checkpoint: I added Recurrence (daily) and SharePoint Get items. I set the site and list name. I'm not sure about the filter column name. Continue.

ASSISTANT: Thanks. Two things to check before chunk 2.

- **Column internal name:** open the list, select **Settings** (gear), then **List settings**, then the Review Date column. The URL or the field name there shows the internal name. Use that name in the filter.
- **Date filter:** a single exact-date match can miss the reminder on any day that is not exactly 14 days out. It is easier to filter for items where the review date is between today and 14 days from today, or to add a condition step in the flow.

**Chunk 2: the condition and the Teams message**
1. Under **Get items**, select **Add an action**, then **Control**, then **Apply to each**. Set the value to **value** (the output of Get items). Power Automate may add this automatically when Get items returns a list. That is expected: each row is handled inside the loop.
2. Inside **Apply to each**, add a **Condition**. Left side: the Review Date value from the current item. Operator: **is equal to**. Right side: an expression, `addDays(utcNow(), 14)` formatted as a date. Apply the date formatting so both sides compare on the same day.
3. In the **If yes** branch, add **Microsoft Teams** then **Post message in a chat or channel**. Choose **Post as Flow bot**, pick the team and channel, and write a message such as "Review due in 14 days: [Title]".
4. Use the **Owner** field to mention the owner. Owner is a person column, so use the owner's email value from the item (`Owner/Email`) when you build the message.
5. Save, then **Test** with a row whose date is 14 days away.

Tell me what you see in the loop and the condition, and I will check it with you.

USER: Checkpoint: Apply to each appeared on its own after I picked Get items. I put the Condition inside it. The Teams step is not showing the Owner email, it only shows the Owner name. What do I do?

ASSISTANT: That is correct so far. Apply to each is wrapping the Condition, which is what you want.

For the owner, the name is what the Owner field returns in the dynamic content list, but the Teams mention needs the email address. Two options:
- **Option A (simplest):** in the Teams message, use the Owner's email from dynamic content if it is listed (look for **Owner Email** or the **Email** sub-field, sometimes under the Owner dropdown or by expanding the Owner field). If it is not there, the list needs the Person column to return more fields, which needs a SharePoint column change, so ask your SharePoint admin.
- **Option B:** use the **Office 365 Users** action **Get user profile (V2)** with the Owner's ID or name, then use the **Mail** output in the message.

Also, make sure the Teams message goes inside the **If yes** branch, not after the Condition. After you add the owner value, run a test with a row whose review date is 14 days away and tell me whether the message arrives and what the flow run history shows.

USER: I don't know the internal name of the column and I'm not sure which admin to ask.

ASSISTANT: That is fine. You can find the internal name without an admin:
1. Open the **Procedure Register** list in SharePoint.
2. Select the **Review Date** column header, then **Column settings**, or open **List settings** and select the column. The address bar will show a field name, or the Edit column page shows it.
3. If you still cannot find it, ask whoever manages the SharePoint site. They can check it quickly.

Once you have the name, the filter for Get items and the condition can both use it. I can also write the exact condition expression if you tell me what you see.

## Proxy notes
- The ASSISTANT had no grounding in any skill or Microsoft-maintained flow guide; every step above was written from general knowledge, as required for Arm A. No files were read or uploaded (none were listed in the persona).
- Improvisation: the persona did not specify whether Copilot had access to the SharePoint PDFs; the Part A answer assumed it could search them and noted permission and staleness caveats in general terms.
- Ungrounded claims the assistant made and could not verify from instructions: (a) that a Copilot agent can be built on the SharePoint site with "Agent Builder or Copilot Studio" and depends on licences (general); (b) the exact Power Automate UI labels and the `Review_x0020_Date` internal-name pattern (general knowledge, not checked against the live product); (c) the claim that Owner email is available as `Owner/Email` in dynamic content, which is not reliable for all Person columns and is stated with more confidence than warranted; (d) the Teams "Post as Flow bot" option name.
- Known weakness in the assistant's advice (not corrected by it): the chunk 1 "is equal to 14 days" filter approach is fragile, and the chunk 2 condition expression was not fully worked through. The assistant did flag the between-range alternative, but did not give a finished, tested expression.
- The user's screenshot checkpoints were handled by text descriptions only, since the assistant could not see the screen and no screenshots were supplied.
- The user's Part B was accepted as given. The "Apply to each" auto-appearance was explained as expected behaviour from general knowledge, which matches the persona's described observation.
- Turn count: 8 assistant turns, stopped after the user's open question about the internal name and admin was answered.
