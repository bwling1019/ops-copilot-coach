# Verified patterns (Microsoft Learn, checked 2026-12-12)

**Before L4, check for a built-in feature** (no build at all): SharePoint list alerts and rules, version
history, retention labels, Power Query. Verified patterns (Microsoft Learn, 2026-12-12):
- *Retention that starts after review:* a retention label can **start the retention period when the
  item is labelled**. One label per document type, applied by the reviewer at review (no build), starts
  the clock at review. A flow can apply it too (action "Apply a Retention Label on the item", Microsoft 365
  compliance connector; whether that connector is premium is not confirmed, so flag it for the program
  team before choosing the flow). A label can also mark
  the item as a record, which blocks edits and deletion. The records team creates and publishes labels.
  Avoid "run a Power Automate flow at the end of the retention period": it needs a premium plan.
  (learn.microsoft.com/purview/retention, learn.microsoft.com/purview/retention-label-flow)
- *Data from a system with no connection:* the person exports the file by hand into a set SharePoint or
  OneDrive folder; a skill or Power Query does the rest. A person can also paste a Copilot result into a
  known list or file that starts a flow. Partly manual is fine when the licence blocks full automation.

