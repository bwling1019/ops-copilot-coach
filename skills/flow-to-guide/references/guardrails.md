# Settings that commonly cause failures

Adapted from the guardrail patterns in PnP sharepoint-skills, power-automate-documentation-and-training
(https://github.com/pnp/sharepoint-skills, MIT licence). Use these to write "Watch out" and
"Troubleshooting" in plain words.

| What you see in the flow | What can go wrong | How to say it in the guide |
|---|---|---|
| A trigger that checks every few minutes ("When an item is created", new email) | Runs pile up; an edited item can look new and run the flow again | "This checks every N minutes. Editing an item may start it again." |
| Split on (trigger setting) | One run per item, so later steps see one item, not a list | "Each new item starts its own run." |
| Trigger conditions | The flow silently doesn't start when the condition is false | "If nothing happens, check the trigger condition first." |
| Create item with no lookup before it | Re-running creates duplicates | "Running it twice creates two items." |
| A condition with an empty branch | People think it failed when it did nothing on purpose | "Items that don't match do nothing — that's intended." |
| Do until without a sensible limit | Loops until the run times out | "Set Count and Timeout so it can't loop forever." |
| Apply to each with concurrency on | Parallel runs overwrite the same variable | "Keep concurrency off if a variable is set inside the loop." |
| Configure run after = failed / timed out | A step that only runs when something broke | "This step only runs if the step before it fails." |
| Two steps after the same step (parallel branch) | Order isn't guaranteed | "These two run at the same time." |
| Fixed IDs, site addresses or emails | Works once, then points at the wrong place | "Change this to your own site / list / person." |
| Initialize variable inside a loop or condition | Not allowed; the designer refuses to save | "Initialize variables at the top level, before any loop." |
| Get items without a filter or Top Count | Only part of the list comes back, or the flow is slow | "Use the filter shown; don't remove Top Count." |
| Rich text or HTML from a trigger into a plain-text column | Raw tags show up | "Convert HTML to text before saving it." |
| Post adaptive card and wait for a response / approvals | The run pauses until someone answers; it can wait days | "The flow waits here until the person responds." |
| Environment variables in fields | Empty value means the step fails | "Set the environment variable, or type your own value instead." |
| Premium connector, or the built-in **HTTP** action (script NOTE says Premium) | Needs Power Automate Premium | "This step needs a Premium licence — check before building." SharePoint's "Send an HTTP request to SharePoint" is Standard; only the script's NOTE decides. |
