---
marp: true
theme: default
paginate: true
header: "Open Source AI Applications · Week 15"
footer: "Hidden Final Evaluation and Development Report"
---

# Week 15
## Hidden Final Evaluation and Development Report

3 × 60-minute blocks

Each block: 20 min explanation/demo + 30 min lab + 10 min break

---

## This Week

| Block | 20 min explanation | 30 min lab |
|---|---|---|
| 1 | Submission and public results | Public check and settings review |
| 2 | Hidden evaluation procedure | Evaluation and processing-flow notes |
| 3 | Report evidence and criteria | Complete the report and submission check |

Keep using your assignment-template repository. Performance and report grades stay separate.

---

<!-- _class: lead -->

# Block 1 · 20 min Explanation
## Preparing the final evaluation

---

## 0–3 min · Presentation and report grades

| Grade component | Evidence this week |
|---|---|
| Presentation score | Submitted chatbot's AI performance on hidden questions |
| Report score | Training items, run experiments, and verification in the development report |

Apply the existing presentation and report weights separately.
Speaking skill and presentation duration earn no points.
School points, deadlines, and submission routes follow the official announcement.

---

## 3–7 min · Same tool, hidden questions

Apply Week 14's [evaluation specification](../week14_chatbot_project/evaluation_spec.md) unchanged.

- API: `student_bot.answer(question)`
- Return fields: `answers`, `sources`, `abstain`
- Fixed documents, model, generation settings, evaluator, and normalization
- Final questions and answers stay private

`train` and `verify` measure only the validation items and the 20 public questions.
Running them as a student does not complete the hidden final evaluation.

---

## 7–11 min · Submission and execution settings

The evaluator must get the same commit and model that the report names.

| Check | Evidence to retain |
|---|---|
| Code | Repository URL and commit ID; only the `MODEL` line changes in the code |
| Project | Python 3.12, `pyproject.toml`, `uv.lock` (unchanged from the template) |
| Model | Download name and GGUF sha256 (`verify`'s values to submit) |
| Execution | Returned fields and errors for a given input |

Do not change the submitted commit or the uploaded model during final evaluation. Record environment issues for the instructor.

---

## 11–15 min · Reproducing the existing project

Review the original structure. Do not reinitialize the existing directory.

```sh
uv init --package --python 3.12 --vcs none wku-bot
```

This week, use your assignment-template repository.
Compare its `.python-version`, `src/`, `pyproject.toml`, and `uv.lock` with the structure above.
Scripts map commands to functions in `botkit.commands`. `uv_build` installs the package.
Install with `uv sync --locked`. Do not edit these files (except the `MODEL` line).

---

## 15–18 min · Public check before final evaluation

Set the harness's `MODEL` to the name of the model you pulled with `ollama pull` before class, then run inside your repository.

```sh
uv run verify
uv run chat <download-name>
```

Check repeated questions, empty input, `/bye` exit, and return format.
Compare `verify`'s output with the run record and note the values to submit.
Student PC speed is not a grade component. Report response time and the environment.

---

## 18–20 min · Block 1 lab handoff

Continue with the [template guide](../../specials/chatbot_finetune/examples/README.md) and the [submission guide](../../specials/chatbot_finetune/examples/submission.md).

1. Check the run to submit, the `MODEL` line, and the environment files.
2. Rerun public evaluation with `verify` and associate the results with that submission.
3. Record the command, message, and stage of any execution error.

Work for 30 minutes, then take a 10-minute break. The next block runs the final evaluation on this same submission.

---

<!-- _class: lead -->

# Block 2 · 20 min Explanation
## Hidden performance evaluation

---

## 0–3 min · Running the hidden evaluation

The evaluator applies the same tool to the fixed submission.

1. Check the submitted commit, the model sha256, and the fixed environment.
2. Pass hidden questions one at a time to `student_bot.answer`.
3. Score format, facts, sources, and abstention using the same rules.
4. Retain item scores, the overall mean, and execution status.

Do not copy hidden questions or answers into student code or public materials.
Students may explain the procedure. Speaking skill and duration earn no points.

---

## 3–7 min · Fixed final evaluation conditions

| Fixed element | Rule |
|---|---|
| Input and evidence | Same dataset version and five document summaries |
| Execution | Same evaluator, harness, generation settings, and environment |
| Matching | Same aliases, NFKC, whitespace rules, and timeout |
| Aggregation | Arithmetic mean of every item, including zeros |

The evaluator applies the same conditions to every submission.
Student PC performance earns no points. Response time is recorded only.

---

## 7–11 min · Checking the item score rules

| Item or status | Score |
|---|---|
| `fact`, `composite` | 80 × fact F1 + 20 × source F1 |
| Fact F1 is 0 | Source credit is also 0 |
| `unknown` | 100 only for `true` abstention and two empty lists |
| Format/execution error or over 30 seconds | 0 for that item |

In v1.1, source F1 counts only cited documents supporting a matched fact in the numerator. The denominator includes all cited documents and all documents required for the item. [Week 14 worked example](../week14_chatbot_project/evaluation_spec.md#사실과-출처-점수)
80/20 weights the item metric. It does not combine performance and report grades.

---

## 11–15 min · Errors and evaluation results

- Invalid format or timeout: retain the item with its zero score.
- Fact, source, or abstention error: retain the evaluator's result.
- Installation or environment failure: report the stage and message.

Do not change scores arbitrarily by confusing environment failures with wrong answers.
If a rerun is needed, the instructor applies the same procedure and records why.
Students do not edit submissions after seeing hidden answers.

---

## 15–18 min · Reviewing the performance result

Results link the submission identifier and settings to item outcomes and the overall mean.

Label public practice and hidden final scores separately.
A strong public score does not replace the hidden final score.
Report response time with its environment. There is no speed bonus.

Include only results released by the evaluator in the report.
Keep hidden questions and answers out of public repositories and report examples.

---

## 18–20 min · Block 2 lab handoff

1. Participate in the instructor's hidden evaluation with the fixed submission.
2. Record its actual state: complete, in progress, or environment failure.
3. Check that any released result belongs to your submission.

While waiting, organize public experiment records and the report.
Do not invent a score for an unfinished evaluation.
Work for 30 minutes, then take a 10-minute break.

---

<!-- _class: lead -->

# Block 3 · 20 min Explanation
## Development report

---

## 0–3 min · Report structure

Compare the [report template](../week14_chatbot_project/report_template.md) with the [rubric](assignment_rubric.md).

| Report criterion | Points | Evidence |
|---|---:|---|
| Purpose and design | 25 | Question/data scope and training-item criteria |
| Implementation understanding | 25 | Template's flow, code locations, and output |
| Improvement experiments | 30 | Baseline run, changed training items, before/after results |
| Limits, reproduction, sources | 20 | Submitted run, `verify`, limits, sources and AI use |

This is the report's own /100 rubric. Existing school report points still apply.
It is separate from performance. Length and speaking skill are not criteria.

---

## 3–7 min · Connecting changes to measurements

| Change | Before | After | Evidence |
|---|---|---|---|
| Training items you changed (run note) | Measured value | Measured value | `runs/README.md` and `compare` output |

Name the baseline run, the changed training items, and the reason first.
Check affected items and results by type as well as the overall mean.
A score marked `*` means the evaluation items changed, so do not compare it directly.
Mark unmeasured cells as “not measured” and explain why.

---

## 7–11 min · Failures and choices

Place one public question, the actual return value, and expected evidence side by side.

Name the missing fact or incorrect document ID instead of just saying “low accuracy.”
Separate confirmed causes from guesses and describe the next check.

Explain why a change was kept, reverted, or not attempted.
Record real attempts and checks even when scores do not improve.
Use public failure examples. Do not copy hidden answers into the report.

---

## 11–15 min · Reproduction, sources, and AI use

- Reproduction: submitted run, `verify` result, Python/uv/Ollama versions, and GPU
- Sources: supplied document IDs and official URLs, plus other references
- AI use: tool, assisted files/scope, and your edits and checks

Include files an AI tool created or edited directly.
Distinguish assistance from the work you can explain and verify.
If no AI tool was used, say so. Exclude secret keys and personal information.

---

## 15–18 min · Checking the two submissions

| Submission | What to check |
|---|---|
| Chatbot and performance evaluation | Link to final results and any unfinished state |
| Development report | Baseline run, changed items, values, failures, reasons, reproduction, sources, AI use |

Report and presentation grades use their respective evidence separately.
Apply the existing presentation and report weights separately.
Check the official announcement for points, deadlines, and submission routes.

---

## 18–20 min · Block 3 lab handoff

1. Complete the report with changed training items, run results, failures, and reasons.
2. Check commands, sources, AI assistance, and your own verification.
3. Confirm that the report's submitted run and model sha256 match the `runs/` record.

Keep unmeasured values and pending evaluation states explicit.
Submit according to the school's official announcement. Finish with a 10-minute break after the 30-minute lab.
