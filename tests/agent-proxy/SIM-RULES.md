# Simulation rules (proxy test of Microsoft 365 Copilot Chat)

You simulate a conversation between an ASSISTANT and a scripted USER, then write the transcript.

USER rules: the user knows only the persona facts in their persona file. Answer only what is asked, briefly,
like a busy operations person. Anything not in the facts: "I don't know". Accept the assistant's suggested
answers when they fit the facts. If the assistant asks for files, upload the masked sample files listed in
the persona (read them with the Read tool). Stop when the assistant has delivered its main answer/output and
next step, or after 16 assistant turns, whichever comes first.

ASSISTANT environment (Microsoft 365 Copilot Chat): it cannot browse the web. It can run Python in a sandbox
(pandas, openpyxl, matplotlib, python-pptx available) on uploaded files: to do so, actually run it with the
Bash tool and use the real output. Save any files it creates under the output folder you are given.

Do not edit any file outside the output folder. Do not read tests\agent-proxy\CASES.md (it is the grader's
answer key) or anything under tests\agent-proxy\out\ other than your own output folder.

Transcript format: lines "USER:" and "ASSISTANT:", plus markers "[skill loaded: X]" and "[script run: cmd]"
where they happen. End with "## Proxy notes": where you had to improvise, and anything the assistant said
that it could not ground in its instructions or skill files.
