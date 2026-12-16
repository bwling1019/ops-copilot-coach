# Power Query "From Folder" and the email table

## Power Query: combine every file in a folder (refreshable, no AI)

Use when the same kind of file arrives every month and the user wants a one-click refresh.

1. Put the files in one folder (OneDrive or SharePoint folder or a local folder). Remove files you do not want
   to combine, or filter them in the next step.
2. In Excel, **Data** tab > **Get Data** > **From File** > **From Folder**. (Menu names can differ between Excel
   versions and Excel for Mac may not show "From Folder": check in your Excel.)
3. Select the folder, then **Combine & Transform Data** (to edit before loading) or **Combine & Load**.
4. In the Combine files dialog, pick the example file and sheet or table; all other files are treated the same
   way.
5. Keep only the columns you need (select them, then **Remove other columns**), then **Close & Load**.
6. Next month: add the new files to the folder and choose **Data** > **Refresh All**.

Limits to say out loud: all files must share the same format and structure; a renamed column such as "Prem Amt"
breaks the combine until the query is adjusted; the key-by-key comparison against a control file is a separate
merge query that the user would add.

## Email table from a scheduled flow (optional, standard connectors)

A flow could read the summary table, build an HTML table and email it. Microsoft documents the pattern:
**Select** (shape columns) > **Create HTML table** > **Send an email (V2)** with the table output in the body.
For a flow open Ask Ops for the Build link.

## Sources (checked with Microsoft Learn search, 2026-12-12)

- Folder connector, Combine & Transform Data / Combine & Load: https://learn.microsoft.com/power-query/connectors/folder
- Combine files overview (same schema, filter file list first): https://learn.microsoft.com/power-query/combine-files-overview
- Combine CSV files: https://learn.microsoft.com/power-query/combine-files-csv
- Daily digest email with a table (Select, Create HTML table, Send an email (V2)): https://learn.microsoft.com/power-automate/email-top-scenarios
- Customize email in flows (HTML body): https://learn.microsoft.com/power-automate/email-customization

Not verified in the search results, so shown as "check in your Excel": the exact ribbon path
**Data** > **Get Data** > **From File** > **From Folder** in the user's Excel version.
