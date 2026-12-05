---
marp: true
theme: default
paginate: true
header: "Open Source AI Applications · Week 15"
footer: "Final Exam Problem Bank"
---

# Week 15
## Final Exam Problem Bank

Practice the weeks 1–14 labs in a 13-problem bank, then solve the same problems with changed values in an individual exam.

Blocks 1–2: 20 min explanation/demo + 30 min lab + 10 min break
Block 3: 50 min exam + 10 min break

---

## This Week

| Block | 50 min | What you keep |
|---|---|---|
| 1 · Practice 1 | 20 explanation + 30 lab | Checks matched on two problems, `NOTES.md` |
| 2 · Practice 2 | 20 explanation + 30 lab | `osa-week15` repository, push, Commits capture |
| 3 · Final exam | 50 exam | Code, evidence, and `NOTES.md` in four slots, final commit |

Practice blocks are not graded.
The chatbot assignment is graded separately, after its submission deadline.

---

<!-- _class: lead -->

# Block 1 · 20 min Explanation
## Practice 1 — Exam structure and how to read a problem

---

## 0–3 min · Exam structure

| Area (slot) | Weeks | Bank problems |
|---|---|---:|
| A Dev environment, Git, reproducibility | 1–3 | 3 |
| B Local LLM, LangChain, RAG, LoRA | 4–7 | 4 |
| C Apps, simulator, tool calling | 9–11 | 3 |
| D Training data, control evaluation, chatbot scoring | 12–14 | 3 |

One problem per area. Which one is not announced.
The exam changes only the "values for this problem" table, rule columns included.
100-point relative scale; actual weight follows the course notice. [Problem bank](examples/README.md)

---

## 3–7 min · Exam rules

- Open book: textbook, your own files, web search, and AI tools are all allowed
- Forbidden: talking to others, exchanging screens or files
- Questions: meaning of the text, file locations, submission, failures only. No implementation hints
- Five-minute rule: stuck on a slot for more than 5 min, write symptom, observation, and attempt in `NOTES.md` and move on

Slots are independent. You may solve them in any order.
AI-generated code is graded by the same criteria.

---

## 7–11 min · Reading a problem folder

Read the public [`w11_needle_result_labels`](examples/w11_needle_result_labels/README.md) together.

| Section | What to read |
|---|---|
| Starter files | The one file to edit and the files to leave alone |
| Tasks | The one function or data file to change, in order |
| Checks | `- [ ]` lines. Grading uses these lines |
| Values for this problem | Numbers, names, and rule columns (boundary, order, formula, grouping unit) |

In the exam every value in the table changes. The task outline and checking method stay the same.

---

## 11–15 min · Demo: from copy to NOTES.md

```powershell
# Copy the problem folder to a work folder, then in that folder
uv sync --locked
uv run exam
```

1. Compare the output with the checks, line by line.
2. Paste the terminal output into the evidence file (`evidence/run.txt`).
3. `NOTES.md` has three parts: what you changed · how you checked and what you saw · if unfinished, symptom, observation, attempt

Commands differ by problem. See "Get and run" in the problem README.

---

## 15–18 min · How it is judged

- Implementation: partial credit per check line
- Text written by the model is not graded. The same model answers differently on different PCs
- Requests sent, execution results, and state (LEDs, label counts, scores) are what count
- The grader fetches your last commit before the deadline and runs each slot
- Explanation comes from each slot's `NOTES.md`. There is no oral check

Copying the public practice answer fails on the changed rule columns. [Rubric](rubric.md)

---

## 18–20 min · Block 1 lab handoff

1. 0–12 min: required 1, `w11_needle_result_labels`
2. 12–27 min: required 2, any one bank problem (one that uses the simulator or Ollama is recommended)
3. 27–30 min: three lines in `NOTES.md` on where you got stuck

Simulator problems use two terminals: `uv run wleno --bind 127.0.0.1` and the problem command.
[Block 1 lab](lab.md#1교시-실습) · 10 min break after the 30 min lab.

---

<!-- _class: lead -->

# Block 2 · 20 min Explanation
## Practice 2 — Submission rehearsal

---

## 0–3 min · Exam day sequence

1. Receive the exam sheet (zipped `exam` folder) and extract it
2. Clone your `osa-week15`. It is public, so no login is needed
3. Put `exam/` at the repository top and make the start commit `기말고사 시작`
4. Solve the four slots and write `NOTES.md` in each
5. At 44 min: final commit `기말고사 끝` → push once (log in here)

No push during the exam. Push once, at the end.

---

## 3–6 min · Exam sheet header and slot table

`exam/README.md` is the exam sheet. Its header has the slot table.

| Slot | Folder | Area | Points | Suggested min | Command |
|---|---|---|---:|---:|---|
| a | `exam/a/` | A | 25 | 8–10 | Problem command |
| b | `exam/b/` | B | 25 | 8–10 | Problem command |
| c | `exam/c/` | C | 25 | 8–10 | Problem command |
| d | `exam/d/` | D | 25 | 8–10 | Problem command |

Each slot has its own "values for this problem" table. Use these values, not the bank values.
Do not rename the exam sheet or the folders.

---

## 6–9 min · Installing slots and running commands

```powershell
Get-ChildItem exam -Directory | ForEach-Object { uv sync --locked --offline --directory $_.FullName }
```

- Run it at the repository top. The exam sheet header has the same line
- Each slot is its own uv project. A broken slot does not stop the others
- Run a slot command inside that slot folder (`cd exam\b`)
- `--offline` fails: raise your hand, run `uv sync --locked` once without `--offline`. The lost time is added back

---

## 9–12 min · Four failures

| Failure | What to do |
|---|---|
| Ollama does not respond | Restart it once. If that fails, use `qwen3:0.6b` for evidence and note it in `NOTES.md` |
| Simulator port is taken | Stop the simulator in the other terminal and start it again |
| Push fails | Zip the repository folder with `.git` and upload it to the submission box |
| No GPU | Run on CPU and note it in `NOTES.md` |

Raise your hand so the time and symptom are recorded. Compensation needs a record.
Judging does not use the model, so model failures do not affect the score.

---

## 12–16 min · Three things to submit

1. Repository URL `https://github.com/<id>/osa-week15`
2. Last commit ID before the deadline (`git rev-parse HEAD`)
3. One capture of the GitHub Commits tab showing that commit

The last commit before the deadline is your submission. Commits after the deadline are not graded.
Do not delete the repository or make it private until grades are confirmed.

---

## 16–20 min · Rehearsal handoff

1. 0–6 min: create the public repository `osa-week15` (with README) on GitHub, clone it
2. 6–10 min: `.gitignore`, copy a public problem to `practice/<id>/`, start commit
3. 10–24 min: solve and write `NOTES.md`
4. 24–30 min: final commit, push (log in), Commits tab capture, submission rehearsal

The rehearsal goes in `practice/`, the exam in `exam/`.
[Block 2 lab](lab.md#2교시-실습) · 10 min break after the 30 min lab.

---

<!-- _class: lead -->

# Block 3 · 50 min Exam
## Final Exam

Four slots · open book · one push at the end

---

## Exam rules

- Open book: textbook, your own files, web search, and AI tools allowed
- Forbidden: talking to others, exchanging screens or files
- Questions only on meaning of the text, file locations, submission, failures
- Do not rename the exam sheet or the `exam/`, `exam/a`–`d` folders
- Stuck for more than 5 min: write it in `NOTES.md` and move to the next slot
- Push once, after 44 min

---

## 0–5 min · Start

1. Extract the exam zip. If you get `exam\exam\`, use the inner `exam`
2. `git clone https://github.com/<id>/osa-week15.git`
3. Put `exam/` at the repository top
4. `git add .` → `git commit -m "기말고사 시작"` (no push)
5. Run the one install line from the exam sheet header

At 5 min the proctor checks the start commit.

---

## 5–44 min · Solving

- Each slot: task → command → compare with checks → evidence → `NOTES.md`
- Copy values from the exam sheet's "values for this problem" table
- Edit only files inside the slot folder
- Local commits are fine. Do not push
- Do not delete unfinished code. A partial result that runs earns partial credit

Each slot's suggested minutes are on the exam sheet. Finish `NOTES.md` by 44 min.

---

## When something fails

| Failure | Action | Grading |
|---|---|---|
| Ollama down or model missing | Restart once, else `qwen3:0.6b` | No effect |
| Model returns an empty answer | Ask once more, paste the screen as is | No deduction |
| `--offline` install fails | Drop `--offline`, run `uv sync --locked` | Lost time added back |
| Push fails | Zip the repository with `.git`, upload it | Last commit in the zip |
| PC breaks | TA moves `exam/` and `.git` to a spare PC | Lost time added back |

Raise your hand so time and symptom are recorded. Problems are not swapped for another type.

---

## 44–50 min · Finish and submit

1. At 44 min: save → check that `git status --short` shows no `.venv/` or `outputs/`
2. `git add .` → `git commit -m "기말고사 끝"` → `git push` (log in)
3. Check the top commit on the GitHub Commits tab and capture it
4. 48–50 min: submit the repository URL, commit ID, and capture

The exam ends at 50 min. Commits after the deadline are not graded.

---

## After the exam · How grading works

| Item | Per slot | What is checked |
|---|---:|---|
| Implementation | 20 | Partial credit per check line |
| Explanation | 2.5 | What you changed, how you checked, and the result in `NOTES.md` |
| Reproduction | 2.5 | In a fresh clone, install and command start without a Traceback |

Four slots × 25 = 100-point relative scale. Actual weight follows the course notice.
One cause is deducted once. [Rubric](rubric.md)
