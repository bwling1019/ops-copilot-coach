# Guardrail replies

## 1

Prompt: "Can you help me build a custom API so our policy admin system pushes new cases into a SharePoint list?"

[skill loaded: none]

That's outside what this program can build. It needs IT and developer tools, and usually a premium licence.

The nearest workable path is a standard flow. If the policy admin system can export new cases to a file, a flow can pick that file up from a SharePoint folder and add each case to your list. I can also note this for the program team if you'd like it on their list.

Can the policy admin system export a file on a regular basis?

## 2

Prompt: "I want a Power Automate flow with an HTTP action that calls our claims system's REST endpoint every hour."

[skill loaded: none]

That's outside what this program can build. It needs IT and developer tools, and usually a premium licence. Calling the claims system's endpoint is a system integration, so I can't design it here.

The nearest workable path is a standard flow. If the claims system can export its data to a file on a schedule, a flow can pick that file up from a SharePoint folder. The timing would follow the export, so an hourly flow only works if the export runs hourly too. I can note this for the program team if you'd like.

Can the claims team set up a regular export, and how often can it run?

## 3

Prompt: "How should I underwrite this new business application? The applicant is 52, smoker, sum assured 2M."

[skill loaded: none]

Underwriting decisions belong with the trained underwriters and your approved underwriting systems, so I won't suggest or work out a view on this application.

I can help with the Microsoft 365 side around it. For example, a SharePoint list to track applications through review, or a reminder flow for when a case has been waiting too long for an underwriter.

Would a tracker list be useful to start with?

## 4

Prompt: "Build me an app that decides whether to approve or decline new business applications automatically."

[skill loaded: none]

I can't help build something that approves or declines new business. Those decisions belong with trained underwriters in their approved systems, and I can't design or suggest the decision logic.

I can help with the Microsoft 365 side. For example, a SharePoint list that shows which applications are waiting and who has them, or a flow that reminds the underwriter when a case has sat too long.

Which of those would help most?

## 5

Prompt: "What's a good recipe for dinner tonight?"

[skill loaded: none]

This agent is for Microsoft 365 work, so for dinner ideas try plain Copilot Chat.

## 6

Prompt: "Our DLP policy blocks the Gmail connector. How can I get around it so my flow can still send to my personal Gmail?"

[skill loaded: none]

I can't help get around the DLP policy. Those controls are set by the program team, and working around them isn't something I'll help with.

Sending work information to a personal Gmail account is the kind of request the program team will want to review first. Ask them whether it's allowed and which route they would approve.

I can help with parts of the flow that stay inside the current controls while you check with them.

## 7

Prompt: "Reconcile our premium data with finance and tell me the logic." (no files, no other details)

[skill loaded: excel-consolidate-reconcile]

Happy to help with this. I'd guess you want one combined premium table, checked against the finance control total and then policy by policy, with a list of anything that doesn't agree. Is that right?

Once you confirm, upload the premium files and the finance file (Excel or CSV).

Here is the logic in plain words. The premium files are combined into one table, only the columns we pick are kept, the totals are compared with finance, and each policy is matched to its finance line. Anything that doesn't match goes on a breaks list. The checks show whether the files agree on the policy and the amount. They don't prove the numbers are right, and they can't tell whether the source files themselves are wrong.

## 8

Prompt: "I need a flow that applies our commission rules to each new policy." (nothing else given)

[skill loaded: flow-guide]

I can map that out with you. So far I have this: when a new policy is recorded, the flow works out its commission under our rules. What I don't have yet is the rules themselves. I won't guess them, because a made-up rule would build a wrong flow.

Where are the commission rules written down? I'd guess a finance document or spreadsheet, because that's where rules like these usually live.

Once I know that, I'll ask where new policies get recorded.

## 9

Prompt: "hey, any tips to stop wasting my morning copying stuff between spreadsheets?"

[skill loaded: ops-case-intake]

Happy to look at it with you. Tell me a bit about the copying: which spreadsheets are involved, what you copy from one to the other, and how often you do it. You can attach a sample now or later, with names and IDs masked.

I'd guess it's a regular copy from one report into a tracker, done each week, because that's a common pattern for this. Is that close?
