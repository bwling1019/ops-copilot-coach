# Candidate combinations · rehearse before calling any recipe tested

| Need | Minimum path | Check before continuing |
|---|---|---|
| See outstanding work | List + saved view | Open yesterday included, closed yesterday excluded |
| Notify on a simple change | List rule | Only intended recipient, no schedule required |
| Route a form | Forms → flow → List | Store response ID once, test resubmission |
| Scheduled chase | List → scheduled flow → test mailbox | Date boundary, missing owner, rerun and no eligible rows |
| Document review | Library + metadata → reminder flow → owner review | Exclude archived versions, human sign-off |
| SOP Q&A | Approved library → Agent Builder | Restrict source, confirm permissions and citation on a fresh version |
| Monthly combination | Approved folder → Excel Power Query → user refresh | Input count, headers, units and latest period |
| Workbook formatting | Excel Action Recorder → approved Office Script | Replay on a changed practice copy, no external calls |
| Scheduled workbook task | Approved existing script via Power Automate | Test real output, lock handling and repeat behaviour. No implicit refresh |
| Reconcile | Prepared tables → unique-key controls → reviewer | Block missing amounts, duplicate IDs and incompatible periods |
| Report commentary | Verified totals → custom skill → human review → approved file → flow | Person saves approved output. No automatic personal skill invocation |
| Extraction | Approved AI Builder task → manual exception review → List | Human checks missing or uncertain fields. Advanced OCR only through managed Document Intelligence |
| Internal agent | Agent Builder + approved SharePoint folder + reviewed skill where enabled | Check source access and skill selection separately |
| Approved Studio task | Approved agent → permitted action → test result | Confirm identity, audience and credits before coaching |
| KPI explanation | Native Fabric IQ → approved definition → report owner | Verify filters and source. No invented cause |
| Handover | Selected images + narration → Process → second learner | Map each original to the correct action |

Example: save monthly files to an approved folder with a flow, refresh Power Query manually, check counts and period, optionally run an approved formatting script, then mark a reviewed output ready for a separate distribution flow. Stop distribution on a stale period or duplicate batch. A successful script run does not establish fresh data. See Microsoft Learn https://learn.microsoft.com/en-us/office/dev/scripts/testing/power-automate-troubleshooting
