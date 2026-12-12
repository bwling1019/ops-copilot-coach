# Skill scoring rubric (coach's score)

Modelled on the four areas Microsoft publishes for Copilot Cowork skill evaluation (25 points each, total 100).
Copilot Cowork is not available to program users, so this is a **self-check using the same areas**, not the
official evaluation. Score honestly; give a one-line reason per area.

Bands: **Excellent** 85 or higher, **Good** 70-84, **Needs work** 50-69, **Poor** below 50.

## 1. Trigger clarity (0-25) - does it fire at the right time?

| Points | What you see |
|---|---|
| 21-25 | Description names the job in one sentence; 3-5 trigger phrases in the user's own words; a "Not for" line naming the neighbour. Under 1,024 characters. |
| 14-20 | Phrases present but generic ("help with reports"), or only 1-2, or no "Not for" line. |
| 6-13 | Describes the topic but has no phrases a person would type. |
| 0-5 | Missing, over 1,024 characters (never loads), or empty. |

## 2. Instruction specificity (0-25) - does it know what to do?

| Points | What you see |
|---|---|
| 21-25 | Numbered steps, one action each; inputs listed; output format exact (headings/columns/file type); checks stated; from real examples. |
| 14-20 | Steps present but vague ("analyse the data"), or output format loose. |
| 6-13 | A paragraph of intentions; Copilot must guess the method. |
| 0-5 | One line, or copies a blank template with no method. |

## 3. Scope boundaries (0-25) - does it stay in its lane?

| Points | What you see |
|---|---|
| 21-25 | States what it does and does not do; names where to go instead; hands off to neighbour skills; no actions it cannot perform (no "update the SharePoint file"). |
| 14-20 | Boundary implied but not stated, or handoff missing. |
| 6-13 | Too broad: would fire on many unrelated requests. |
| 0-5 | Claims abilities a skill does not have, or overlaps another skill with no handoff. |

## 4. Robustness (0-25) - does it handle unexpected input safely?

| Points | What you see |
|---|---|
| 21-25 | Missing, wrong-format, duplicate, empty and oversize inputs each have a defined response; never invents values; says plainly when it cannot finish; script (if any) stops with a plain message; personal data masked. |
| 14-20 | Missing input handled, other cases not. |
| 6-13 | Generic "ask if unclear". |
| 0-5 | Nothing about failure; likely to give a confident wrong or partial answer. |

## Hard fails (fix before showing any draft)

- Description over 1,024 characters (the skill never loads).
- No trigger phrases (the skill never fires).
- No "Not for" line, or description so broad it fires wrongly.
- Name not 1-64 characters of lowercase letters, digits and single hyphens, or not equal to the folder name.
- SKILL.md over 20,000 characters.
- Real personal or customer data inside any skill file.
- Two skills competing for the same requests with no handoff line.

## Failure to fix table (for test results)

| Symptom | Likely cause | Fix |
|---|---|---|
| Does not fire on a should-trigger prompt | No matching phrase, or description too long/abstract | Add the user's real wording; shorten |
| Fires on a near-miss | Description too broad, no "Not for" | Narrow; add "Not for ... use X" |
| Fires but output is wrong shape | Output format loose | Define headings/columns/file type |
| Fires but skips a check | Check buried in prose | Make it a numbered step and a stated check |
| Produces a partial result silently | No edge case rule | Add "stop, say exactly what is missing, ask once" |
| Two skills both fire | Overlap | Add a handoff line in both |
| Works once, fails after an edit | No regression run | Re-run all pack prompts after every change |

## Sources (verified on Microsoft Learn, 2026-12-12)

- Four scoring areas (25 points each), bands, common issues (description over the limit never loads; no trigger phrases never fires; too broad fires wrongly; competing skills need an explicit handoff): https://learn.microsoft.com/copilot/cowork/use-cowork#cowork-skills
- Chat skill test list (explicit selection, automatic invocation on, off, missing inputs, ambiguous requests, script failures); upload as `SKILL.md` or a ZIP with `SKILL.md` at its root and no extra enclosing folder; script runtime limits (no network, no installs); Premium and Information Barriers restrictions: https://learn.microsoft.com/plugins/build-copilot-chat-skills
- Judge response correctness separately from evidence the skill was invoked; silent fallback or an incomplete result is a failure: https://learn.microsoft.com/plugins/integrate-test-plugin-components

Direct page fetches failed in the search tool; the content above came from Learn search results. Not re-verified
here (taken from the program's authoring brief, checked there on 2026-12-12): description 1,024-character limit,
name rules, 20,000-character limit, 8 skills per agent, skills not shared across agents. Check in your tenant if
the upload screen says otherwise.
