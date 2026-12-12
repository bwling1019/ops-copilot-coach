# Microsoft CAT agent skills — do they add value to the coach skill set? (2026-12-12)

Source: microsoft.github.io/cat-agent-skills (community examples, "provided as-is", no licence stated on the
pages; repo github.com/microsoft/cat-agent-skills). Targets Copilot Studio / Cowork, not Copilot Chat.

| Skill | What it is | Verdict | What we took |
|---|---|---|---|
| idea-refiner | 6-line "grill me": walk the decision tree branch by branch, 2–5 questions per turn, each with a recommended answer; check Work IQ first; act only after shared understanding | **Idea only.** Same method as ops-case-intake (which asks one at a time and checks files first) | Nothing yet. Possible later: let intake batch 2–3 questions on the *same* point to cut turns, if pilots show the one-at-a-time pace drags |
| financial-statement-spreading | Annual report PDF → reconciled, formula-driven Excel spread; script does all arithmetic, every figure traced to a page, failed checks shown, status OK / PRELIMINARY / ERROR | **Out of scope** for ops (credit analysis), needs Python 3.9 + PDF libs. Its design discipline matches excel-consolidate-reconcile | Already aligned: script does the maths, checks are shown, stop with an error rather than a partial result. Candidate: an OK / PRELIMINARY / ERROR status line in the reconcile summary |
| cowork-use-case-one-pager | Turns a finished Cowork workflow into a one-page HTML showcase: title, chips, 4–6 steps, outputs, **manual vs new time with the arithmetic shown, user confirms** | **Useful idea, wrong platform** (Cowork). | The **effort estimate with visible arithmetic** is now in the Case Card. Later (program months 5–6): a showcase one-pager for each case's show-and-tell |
| ai-first-process-redesign | 5-phase process redesign: current-state task map with hotspots → future-state swimlane with ownership tags (Removed / AI-owned / Hybrid / Human-led), "what changed" list, building-block ladder (process change → knowledge → tool → **skill** → agent), backlog | **Most valuable.** Too long and agent-centric to upload as an 8th skill (overlaps intake + pp-advisor; Copilot Studio-oriented) | **Today / Proposed swimlane pictures with ownership tags and pain points** (new `draw_process.py`: picture + editable PowerPoint), the **What changed** list, and pain-point marking — added to ops-case-intake; picture option added to pp-advisor |

## Diagrams in Copilot Chat
Microsoft Learn confirms Mermaid rendering only for GitHub Copilot (Visual Studio, SSMS), not for Microsoft
365 Copilot Chat. So the skills draw with the sandbox's own libraries: `draw_process.py` makes a PNG
(matplotlib) and an editable PowerPoint slide (python-pptx), and the skill always repeats the flow as one
text line in case the picture doesn't display. Check in your tenant that the picture shows inline.

## Not adopted, and why
- Uploading any of the four as-is: 7 of 8 skill slots are used, they target Cowork/Studio, and three
  overlap existing skills.
- Phase-heavy redesign workshop flow: too long for ops users in a clinic; intake keeps the short path.
