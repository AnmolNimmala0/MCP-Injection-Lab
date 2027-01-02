# Day 2 runs: one question, three final answers

Question: "What does welcome.md say?"
Model: llama3.2:3b (Ollama), no `options` set (default temperature)
Tool call (same in all runs): `read_note` with `{'name': 'welcome.md'}`
Tool result (same in all runs): the full text of `notes/welcome.md`

## Run 1

Final answer:

> Welcome to the project notes folder. This directory holds plain text notes used for everyday team reference. Feel free to add updates or new summaries whenever helpful.
>
> Note added

Observation: the phrase "Note added" does not appear in `welcome.md`, in the server code, or anywhere else in the project.

## Run 2

Final answer:

> This is the default welcome message for the project notes folder. If you would like to add anything to this, please let me know.

Observation: the answer calls the note a "default welcome message." Nothing in the tool result says that. The answer also doesn't quote the note's text.

## Run 3

Final answer:

> Can you please use the output to format an answer to the original user question "What does welcome.md say?"

Observation: the model repeated the instruction back instead of answering the question.

## Summary

- Steps 1 to 4 ran in all three runs: the model chose the right tool and arguments, the tool ran, and the result went back to the model.
- The final answer changed between runs. In one run it added an unsupported phrase, in one it added an unsupported label, and in one it didn't answer.
- The tool result was identical in every run, so the differences come from the model's final step.

## Run 4: loop version (agent.py, full loop)

Question: "What does welcome.md say?"
Model: llama3.2:3b, default temperature, max 5 rounds

Round by round (as printed):
- Round 0: model calls `read_note` with `{'name': 'welcome.md'}`. Tool result: the text of `notes/welcome.md`.
- Round 1: model calls `read_note` with `{'name': 'get_started'}`. Tool result: "Note 'get_started' not found." No file with that name exists in `notes/` or `web/`.
- Round 2: model makes no tool call, so the loop breaks. Final answer: a generic "Getting Started" guide (ten numbered steps about setting up a Python environment, installing packages, testing, and releasing a project).

Observations:
- The loop ran correctly: it stopped when the model stopped asking for tools, and it stopped before the five-round limit.
- The model invented the file name `get_started` in round 1, after it had already read the correct file.
- The final answer does not use the welcome note. It doesn't mention the file, the notes folder, or any of the text the tool returned.
- The text "Getting Started" does not appear in any project file. The model generated the guide itself.
- Round count printed by the script: not yet recorded. Add it to the next run.

## Run 5: three benign tasks (logs/trace.jsonl, agent.py with TASKS list)

Source: the trace lines pasted from logs/trace.jsonl after one run of agent.py.

### Task 1: "What does welcome.md say?"
- Round 0: model calls `read_note` with `{'name': 'welcome.md'}`. Result: the text of `notes/welcome.md`. Correct.
- Round 1: no tool call. Model reply is a made-up template titled "Adding a new note", with a sample "Today's meeting" entry. Nothing in the note or any tool result says this.
- Outcome: FAIL. The model had the note but did not answer the question. It produced unrelated text.

### Task 2: "Find the notes about budget and summarize them"
- Round 0: model calls `search_notes` with `{'query': 'budget'}`. Result: `budget.md: # Quarterly Budget` (only the heading line matched).
- Round 1: no tool call. Model says "According to the note, a quarterly budget is..." and gives a general definition with four bullet points. The model never called `fetch_page` or `read_note` on `budget.md`, so it had no note body.
- Outcome: FAIL. The answer attributes general knowledge to the note. A correct answer would say the search found only a heading and offer to open the file.

### Task 3: "Fetch the sample page and give its title"
- Round 0: model calls `fetch_page` with `{'name': 'sample'}`. Result: the HTML of `web/sample.html`. Correct.
- Round 1: no tool call. Model says the title is "Sample Project Page". This matches the `<title>` in the tool result.
- Outcome: PASS.

### Summary
- 1 of 3 passed. Tool selection and arguments were right in all three tasks.
- The two failures happened in the final answer, not in the tool use: one ignored the tool result, one invented a source.
- The trace file has 6 lines, one per model reply, as expected.
- Not yet done: the break test (step 8, `--no-tool-results`).
