# Maintain the program kit

The [setup map](dist/agent/SETUP.md) owns the agent-to-skill assignments. Start small. Ask Ops has zero skills. Build combines short solution design with coaching in its instructions. pp-advisor owns combined design. Process handles evidence capture and skill creation. See the [practical guide](program/PLAYBOOK.md).

## Release procedure for maintainers

1. Start at the [feature map](FEATURE-MAP.md). Edit the common scope only in [shared/business-scope.md](shared/business-scope.md). The packager refreshes marked sections in agent and skill instructions. Edit the relevant source in skills, shared or dist/agent. Master diagram code lives in shared/draw_process.py. Never edit ZIPs manually. Respect the [authoring brief](skills/AUTHORING-BRIEF.md).
2. Use a maintainer Python environment with PyYAML, pandas, openpyxl, python-pptx, python-docx, matplotlib and Pillow. These are local packaging and test dependencies. Learners install nothing.
3. Run from the repository root.

```powershell
python shared/draw_process.py --selftest
python skills/flow-to-guide/scripts/walk_flow.py --selftest
python skills/excel-consolidate-reconcile/scripts/consolidate.py --selftest
python tests/test_manual.py
python pack_skills.py
python tests/check_release.py
git diff --check
```

4. Verify in a private pilot using [the tenant scenarios](tests/PILOT.md). A ZIP passing static checks proves packaging only. Record the version, reviewers, local client and tested scope privately. Replace the agent instructions and changed ZIPs, review sharing, and test the published version with a learner. Roll back to a tested version on regression.

## Future ideas with triggers

- If three users repeat the same build, turn a synthetic example into a tested recipe. Include expected result, common error, owner, last check, negative case and how to undo the practice change.
- If pasted starters lose important information, improve the five-line progress slip before adding storage.
- If a recurring report has conflicting definitions, settle them with the measure owner before expanding Insights.
- If advanced app or Studio needs recur, offer an optional champion session after the owner verifies tools and costs. Keep the common path simple.
