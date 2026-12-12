# Power Automate behaviour a guide must respect

Every rule below was checked on Microsoft Learn on 2026-12-12. The URL is the source. Rules that could not
be verified were left out (see "Not included" at the end). Say these in plain words; don't quote them.

## Rules

1. **Initialize variable goes at the top level only.** You can declare variables only at the global level,
   not inside scopes, conditions or loops. One **Initialize variable** action creates one variable.
   Guide: add it straight under the trigger, before any loop or condition.
   https://learn.microsoft.com/power-automate/create-variable-store-values#initialize-a-variable

2. **Increment variable must sit inside the loop it counts for.** Learn's loop-counter example puts
   **Increment variable** inside **Apply to each**. Apply to each loops run one item at a time by default;
   turning concurrency on (settings) means several items run at once, so don't set the same variable inside
   such a loop.
   https://learn.microsoft.com/power-automate/create-variable-store-values#example-count-email-attachments-with-a-loop-counter-variable
   https://learn.microsoft.com/power-automate/guidance/coding-guidelines/implement-parallel-execution#control-concurrency-in-apply-to-each-loops

3. **SharePoint Get items: Filter Query uses the column's internal name, not the display name.**
   Verified part: Filter Query is an OData filter (for example `Location eq 'Midwest'`,
   `startswith(Title, 'A')`, lookup `Country/Title eq 'New Zealand'`), supported comparisons are lt, le, gt,
   ge, eq, ne, and in the column name spaces are replaced with `_x0020_` (so "Start Date" is
   `Start_x0020_Date`). Order By uses the same names. How to find the exact name: not stated on this page,
   so the safe check is to run the flow once and open the **Get items** output in the run history, where the
   names appear, or ask the user for a screenshot of that output. Say "check the name on screen" rather than
   guessing a renamed column.
   https://learn.microsoft.com/sharepoint/dev/business-apps/power-automate/guidance/working-with-get-items-and-get-files#filter-queries

4. **Get items: Top Count and pagination.** The default is 100 items. You can raise Top Count (under
   **Advanced options**) up to the list view threshold of 5,000; going over 5,000 makes it fail. On lists
   with more than 5,000 items, a filter query can return nothing if no matching item is in the first 5,000
   unless **Pagination** is turned on in the action's **Settings** tab. Do not quote a pagination threshold
   number for SharePoint; tell the user to set it above the number of items they expect and check the
   Settings tab on screen. Lookup columns: at most 12 per list or the action fails.
   https://learn.microsoft.com/sharepoint/dev/business-apps/power-automate/guidance/working-with-get-items-and-get-files#item-limits
   https://learn.microsoft.com/sharepoint/dev/business-apps/power-automate/sharepoint-connector-actions-triggers

5. **Dates and time zones.** `utcNow()` is always UTC. `addDays(utcNow(), 7)` or `addDays(utcNow(), -30)` add
   or subtract days. `formatDateTime(utcNow(), 'yyyy-MM-dd')` gives a date-only text.
   `convertTimeZone(timestamp, sourceTimeZone, destinationTimeZone, format)` converts, for example
   `convertTimeZone(utcNow(), 'UTC', 'Eastern Standard Time', 'yyyy-MM-dd HH:mm')`; time zone names are the
   Windows names (punctuation may need removing). Parsing a text date without a locale can swap month and
   day: `parseDateTime(text, 'en-US')`. A scheduled flow's time of day is set on the Recurrence step
   (check the time zone shown there on screen). Date-only SharePoint columns: not verified, so tell the
   user to compare the column value with the filter text in the run history.
   https://learn.microsoft.com/power-automate/expression-cookbook#date-and-time
   https://learn.microsoft.com/power-automate/date-time-values
   https://learn.microsoft.com/power-automate/convert-time-zone
   https://learn.microsoft.com/azure/logic-apps/expression-functions-reference#date-and-time-functions

6. **Trigger conditions.** On the trigger's **Settings** tab, **Trigger conditions** > **+ Add**. Every
   condition must start with `@`. Several conditions must all be true; for "any of these" use
   `@or(test1, test2)`. When the condition is false the flow does not run (in run history the trigger check
   shows as skipped), which is the first place to look when "nothing happens".
   https://learn.microsoft.com/power-automate/customize-triggers#use-trigger-conditions-to-reduce-flow-runs
   https://learn.microsoft.com/troubleshoot/power-platform/power-automate/flow-run-issues/triggers-troubleshoot#trigger-not-firing

7. **Polling triggers, delay and duplicates.** A polling trigger (for example SharePoint "When an item is
   created or modified") checks periodically, so the run may come minutes after the change, and one run may
   gather several changes or edits. Flow actions can occasionally run more than once, so design flows that
   create things to check first (for example look for the item before **Create item**). Turning a flow off
   and on: a polling trigger processes everything that happened while it was off.
   https://learn.microsoft.com/sharepoint/dev/business-apps/power-automate/sharepoint-connector-actions-triggers (Flow runs)
   https://learn.microsoft.com/troubleshoot/power-platform/power-automate/flow-run-issues/triggers-troubleshoot#flow-or-actions-run-multiple-times
   https://learn.microsoft.com/power-automate/guidance/coding-guidelines/optimize-power-automate-triggers#types-of-triggers

8. **Conditions with empty values.** `empty(value)` is true for both null and an empty string `''`;
   `empty()` on a number throws an error. `coalesce(a, b)` skips null but NOT an empty string. A null input
   to an expression that wants text can fail with "InvalidTemplate ... value is of type 'Null'"; guard it
   with a **Condition** (is not equal to `null`) or `coalesce(value, '')`.
   https://learn.microsoft.com/power-automate/expression-cookbook#conditionals-and-logic
   https://learn.microsoft.com/troubleshoot/power-platform/power-automate/flow-run-issues/getting-errors-null-fields

9. **Error handling: Configure run after and Scope.** On an action's menu choose **Configure run after** to
   run it when the previous step has failed, is skipped, has timed out or is successful. Group steps in a
   **Scope** (a container) and set the next step to run after the scope fails: a simple try/catch.
   Retry policy is on the action's settings.
   https://learn.microsoft.com/power-automate/guidance/coding-guidelines/error-handling
   https://learn.microsoft.com/power-automate/scopes

10. **Teams: post as Flow bot vs user.** In **Post message in a chat or channel** (the designer may show it as
    "Post message in a chat or channel"; check the name on screen), **Post as** can be **Flow bot** (a generic
    sender, not tied to a person) or **User** (sent as the person signed in to the Teams connection, usually
    the flow owner). **Post in** is **Channel**, **Group chat** or **Chat with Flow bot** (message a person).
    Limits: the group chat list shows only the 50 most recent chats; private channels are not supported; a
    message cannot be marked Urgent or Important.
    https://learn.microsoft.com/power-automate/teams/send-a-message-in-teams

11. **Approvals: the flow waits.** **Start and wait for an approval** pauses the run until the person
    responds. A run lasts at most 30 days, and pending steps like approvals time out after that. An
    approvals page also says an approval flow can wait 28 days, so say "about a month" and show both pages.
    For approvals that may take longer, Learn describes using **Create an approval (v2)** with Dataverse and a
    second flow for the response (that needs a premium check). The approval stays in Approvals after the
    flow times out. Approval type decides what runs next (for example "everyone must approve").
    https://learn.microsoft.com/power-automate/limits-and-config#duration-and-retention-limits
    https://learn.microsoft.com/power-automate/approvals-known-issues
    https://learn.microsoft.com/power-automate/modern-approvals#create-long-running-approvals

12. **Ownership and connections.** Co-owners can edit, view run history, start/stop and delete the flow, and
    add other owners but not remove the creator. They cannot change the credentials of a connection another
    owner created (they can switch the flow to their own connection). The flow uses the owner's connections,
    so Teams "as User" posts as the owner. If the owner leaves, approvals can fail with
    ApprovalConnectionOwnerNotFoundInGraph until an owner replaces the connection. Advise adding a
    co-owner for any flow the team depends on. Run-only sharing applies to flows people start themselves.
    https://learn.microsoft.com/power-automate/guidance/coding-guidelines/understand-access-to-flows#co-ownership-of-flows
    https://learn.microsoft.com/power-automate/guide-to-cloud-flow-sharing-permissions
    https://learn.microsoft.com/troubleshoot/power-platform/power-automate/approvals/common-errors-creating-and-assigning-flow-approvals#common-errors

13. **Flow run limits.** Run duration, retention, request limits and Apply to each item limits vary by plan;
    don't copy numbers into a guide. Link the page instead.
    https://learn.microsoft.com/power-automate/limits-and-config

## Not included (could not verify; say "check on screen")

- That **Apply to each** is added automatically when you pick an array's field. Learn's tutorials add
  **Apply to each** by hand and put the array in its field. Guide: add **Apply to each** yourself, put the
  list from the earlier step (for example **value** from **Get items**) in "Select an output from previous
  steps". If the user sees the loop appear on its own, accept it and check the screenshot.
- How to read a column's internal name from SharePoint settings (see rule 3).
- A SharePoint pagination threshold number (see rule 4).
- Date-only column behaviour (see rule 5).

## Three starting patterns (not tested recipes)

These are text patterns only. Label every step "(not from a tested recipe)". Adapt names, columns and
recipients; confirm each field on screen. Action names follow the designer wording.

### Pattern - date reminder (scheduled)
Goal: remind owners 30 days before a review date.
1. **Create** > **Scheduled cloud flow**; set a daily repeat at a time such as 08:00 and check the time zone
   shown (rule 5). Trigger is **Recurrence**.
2. **Get items** (SharePoint): Site Address and List Name from the lists dropdown. Filter Query, with the
   column's internal name (rule 3), for example: `ReviewDate eq '` then an expression
   `formatDateTime(addDays(utcNow(), 30), 'yyyy-MM-dd')` then `'`. Top Count: a number above the expected
   matches (rule 4). Rename to **Get due items** only if a later step uses it by name.
3. **Apply to each**: in "Select an output from previous steps" choose **value** from **Get due items**
   (dynamic content). Everything below sits inside it.
4. **Post message in a chat or channel** (Teams), inside the loop: **Post as** Flow bot, **Post in** Channel
   (or Chat with Flow bot to message the owner), Message with dynamic content **Title** and the owner's name
   or email column. Check the loop shows the Teams step inside it.
Why: filtering in Get items keeps the loop small. Test with a made-up item whose review date is 30 days away.
If nothing is returned, open the Get items output in run history and compare the date text to the filter.

### Pattern - weekly digest (scheduled)
Goal: email me a weekly list of overdue items.
1. **Create** > **Scheduled cloud flow**; repeat every 1 week, choose the day and time, check the time zone.
2. **Get items** (SharePoint): Filter Query `DueDate lt '` + expression
   `formatDateTime(utcNow(), 'yyyy-MM-dd')` + `'` and `Status ne 'Done'` joined with `and` (column names:
   rule 3). Top Count: above the expected number (rule 4). Rename to **Get overdue** if used later.
3. **Create HTML table** (a Data Operation action; confirm the name on screen): From = **value** from
   **Get overdue** (dynamic content); Columns: Custom, and choose the columns you want to show.
4. **Send an email (V2)**: To = the recipient; Subject typed; Body = the **Output** of **Create HTML table**
   (dynamic content). If Get items returns nothing, the email would be empty; add a **Condition** that checks
   `length(body('Get overdue')?['value'])` is greater than 0 before sending, if the user doesn't want an
   empty email. (Condition pattern, not tested.)
Why: one email with a table is one send, not one per item.

### Pattern - Forms response to list (automatic)
Goal: save Microsoft Forms responses to a SharePoint list.
1. **Create** > **Automated cloud flow**; trigger **When a new response is submitted**; choose the form in
   Form Id.
2. **Get response details**: Form Id the same form; Response Id from the trigger (dynamic content).
   Rename to **Get response details** only if the name is used in an expression; usually dynamic content
   needs no rename.
3. **Create item** (SharePoint): Site Address and List Name; fill each list column with the matching
   question from **Get response details** (dynamic content, lightning icon).
Why: the trigger only says that a response exists; Get response details returns the answers. A polling-style
duplicate is unlikely here, but a re-run creates a second item (rule 7). Test by submitting the form with a
made-up answer.
