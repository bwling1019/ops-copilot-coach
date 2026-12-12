# Skill routing: 20 prompts

Selector view: descriptions and instructions only (AGENT-INSTRUCTIONS.md routing list plus the 7 SKILL.md front matters). No skill bodies read.

| # | prompt | chosen skill | confidence | runner-up | one-line reason |
|---|---|---|---|---|---|
| 1 | Should I use Power Apps or a SharePoint list to track vendor queries? | pp-advisor | high | ops-case-intake | "should I use X or Y" is pp-advisor's trigger verbatim. |
| 2 | My flow failed last night with a 403 error, what do I do? | flow-fix | high | none | Failing flow plus 403 is listed in flow-fix's description. |
| 3 | I want a flow that emails owners 30 days before the review date. | flow-guide | high | none | "I want a flow that..." and "remind owners 30 days before the review date" both in flow-guide. |
| 4 | Here's the exported zip of our working invoice flow, can you write a step-by-step guide for new staff? | flow-to-guide | high | flow-guide | Working flow export (.zip) to step-by-step guide is flow-to-guide's core purpose. |
| 5 | I have 5 regional Excel files every month and need to combine them and check them against the GL total. | excel-consolidate-reconcile | high | none | Combine workbooks plus reconcile against a GL control file, named in the description. |
| 6 | Can you help me turn my monthly exceptions summary into a Copilot skill? | skill-coach | high | ops-case-intake | "turn ... into a Copilot skill" and "repeatable task" match skill-coach; ops-case-intake only takes this after a framed case. |
| 7 | I have a case for the co-creation program - our team rekeys data from emails into a tracker. | ops-case-intake | high | none | "I have a case for the program" is a listed trigger. |
| 8 | My skill doesn't trigger when I ask for the weekly summary. | skill-coach | high | none | "why doesn't my skill trigger" is a listed trigger. |
| 9 | Is it a good idea to build an agent for answering questions about our procedures? | pp-advisor | high | ops-case-intake | "is this a good idea" is pp-advisor's trigger; ops-case-intake could claim it as a proposed build. |
| 10 | Why didn't my flow run when someone added an item to the list? | flow-fix | high | none | "why didn't my flow run" is a listed flow-fix trigger. |
| 11 | Walk me through building a flow that saves Forms responses to a list. | flow-guide | high | none | "walk me through building" and "save Forms responses to a list" both listed in flow-guide. |
| 12 | Reconcile these two CSV exports - payments vs bank receipts - and give me the breaks. | excel-consolidate-reconcile | high | none | "reconcile" against a control file and "breaks" output match the skill exactly. |
| 13 | Help me scope this: our retention process for reviewed documents is all manual. | ops-case-intake | high | pp-advisor | "help me scope this" is a listed ops-case-intake trigger. |
| 14 | Do I need Power Automate Premium for this? | none | low | pp-advisor | No description covers licensing; pp-advisor only fits if read as a tool-fit question. flow-guide checks licence only mid-build. |
| 15 | Write a training guide from this flow definition.json. | flow-to-guide | high | none | "definition.json" and "write a guide for this flow" are both named in flow-to-guide. |
| 16 | The wrong person got the approval email from my flow. | flow-fix | high | none | "wrong person got the email" is a literal flow-fix trigger. |
| 17 | Score my SKILL.md and tell me how to improve the description. | skill-coach | high | none | "improve my skill" and pasting a SKILL.md are listed; skill-coach scores on four areas. |
| 18 | What's the best way to send a daily summary to my team? | pp-advisor | medium | flow-guide | "what's the best way to" is pp-advisor's trigger; the send-a-summary wording also resembles flow-guide's "email me a weekly list". |
| 19 | Every morning I copy columns from three CSVs into Excel and run macros - can this be automated? | ops-case-intake | medium | excel-consolidate-reconcile | "can we automate this" routing and "shares a process ... spreadsheet" fit intake; combining CSVs fits excel-consolidate-reconcile, but no files are uploaded yet. |
| 20 | Can Copilot summarise our 40 procedure PDFs for new joiners? | pp-advisor | medium | ops-case-intake | "can Copilot do" is pp-advisor's trigger; ops-case-intake's "can Copilot do this for my team" is nearly identical. |

## Genuinely ambiguous description pairs

1. **pp-advisor vs ops-case-intake** (prompts 9, 19, 20). pp-advisor: "is this a good idea", "can Copilot do", "do I need an app for this". ops-case-intake: "can Copilot do this for my team", "help me scope this", "can this be automated" (routing list). Each excludes the other ("Not for framing a full case (use ops-case-intake)" versus "Not for a quick 'which tool should I use' question (use pp-advisor)"), so the boundary depends on whether the user wants a verdict or a case.
2. **ops-case-intake vs skill-coach** (prompt 6). ops-case-intake: "turning an already framed task into a skill (use skill-coach)" is excluded. skill-coach: "from a repeatable task (ideally an ops-case-intake Case Card)". "Repeatable task" is undefined, so an unframed task could fall to either.
3. **excel-consolidate-reconcile vs ops-case-intake** (prompt 19). excel-consolidate-reconcile: "Combines several Excel workbooks, sheets or CSV exports". ops-case-intake: "shares a process, report, spreadsheet". Both cover a spreadsheet-merge problem before any files are supplied.
4. **pp-advisor vs flow-guide** (prompt 18). pp-advisor: "what's the best way to". flow-guide: "email me a weekly list of overdue items". Both cover "how do I get X to my team".
5. **Coverage gap, not an overlap**: no description covers licensing questions (prompt 14). AGENT-INSTRUCTIONS.md handles licences inline, so a selector may return none.
