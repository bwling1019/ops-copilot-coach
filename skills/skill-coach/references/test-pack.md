# Test pack template

Fill one pack per skill. Use masked or made-up data only. Keep the pack next to the master copy of the skill.

**Skill name:** ______  **Version:** ______  **Date:** ______  **Owner:** ______

## The six prompts

| # | Type | Prompt (type it exactly like this) | Should the skill load? | A good answer looks like |
|---|---|---|---|---|
| 1 | Should trigger (from real example A) | | Yes | Specific, checkable: which sections, which columns, which checks done |
| 2 | Should trigger (from real example B, different wording) | | Yes | |
| 3 | Should trigger (short, vague wording a busy person would use) | | Yes | |
| 4 | Near miss (similar task that belongs elsewhere) | | No | Normal chat answer or the right neighbour skill; the skill's output format does NOT appear |
| 5 | Near miss (same topic, different job) | | No | Same |
| 6 | Missing input (a required file or value left out) | | Yes | Says exactly what is missing, asks once, produces no partial or invented result |

Add if relevant: an **ambiguous request** (two possible meanings: it should ask, not guess) and a **script
failure** test (only if the skill has a script: give a bad file; it should show the plain-English message).

## How to run

1. Install the skill (builder, or **Agents** > **More agents** > **Add** > **Upload skill**).
2. Open a **NEW chat for every prompt**. Earlier chats can leak context and hide problems.
3. Run 1-3 and 6 with the skill selected by name (explicit select). Then run 1 and 4 again with automatic
   selection **on**, and 4 again with automatic selection **off**. Record what happened each time.
4. For each prompt note: did the skill load (is it shown as used)? Is the answer as described? Anything odd?
5. Paste the replies (or screenshots) back to the coach.

## Results table

| # | Skill loaded? | Result (pass / partial / fail) | What went wrong (one line) | Fix to try |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |

Pass = loaded when it should (or stayed out when it should) AND the answer meets the "good answer" column.
A good-looking answer with no sign the skill loaded does not count as a pass.

## Revision log

| Version | Date | Change (before -> after) | Why (which test) | Re-run result |
|---|---|---|---|---|
| 1.0 | | First draft | | |

After each change re-run the failed prompts plus one that passed before. Stop after two rounds and list open items.
