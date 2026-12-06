---
marp: true
theme: default
paginate: true
---

<!-- _class: lead -->

# Fine-Tuning the Final Chatbot
## Raising the Score with Data

Complete one training and comparison workflow in a single lecture.

[Lab](lab.md) · [Template guide](examples/README.md) · [Submission](examples/submission.md)

---

## Students Edit the Training Questions

| Student work | Template work |
|---|---|
| Edit questions and answers in `data/` | Validate data and build training examples |
| Write a memo of the change and reason | LoRA training → merging → GGUF conversion |
| Compare responses and scores | Ollama registration → evaluation → records |
| Select a run to submit | Verify the file and scores with `verify` |

The chatbot project uses this template.
The harness retrieves documents, builds messages, calls the model, and processes the reply.

---

## Prepare the Baseline Model and Record Before Class

Run these commands in the template root.

```powershell
uv sync --locked
uv run prepare
```

The base model is `Qwen/Qwen2.5-0.5B-Instruct`.
`prepare` downloads the converter, registers `wku-base`,
and creates the baseline record in `runs/run-00/`.

The reference setup is an NVIDIA GPU with 8 GB VRAM. See the [lecture guide](README.md#기준-pc-실측) for measurements.

---

## Training and Evaluation Use Separate Question Sets

| Set | Location | Purpose |
|---|---|---|
| train | `data/train_*.json` | Training data edited by students |
| valid | `data/valid_*.json` | Validation of changes |
| public | `src/shared/data/public_*.json` | The 20 public questions from Week 14 |

Keep validation and public evaluation questions out of training.
Scores from different evaluation sets cannot be compared directly.

Final performance is scored on private questions of the same format.

---

## Make the First Run with the Provided Data

```powershell
uv run check
uv run train "provided questions"
```

Read the errors, warnings, example count, and exclusion reasons.
`train` handles training, merging, conversion, registration, and evaluation.

`run-00` is the baseline and `run-01` is the first trained result.
These numbers assume a fresh folder. `check` shows the next run number.

---

## A Training Example Uses the Actual Request Format

```python
documents = student_bot.retrieve(question["question"])
conversation = student_bot.messages(question["question"], documents)
```

The target JSON is appended as an `assistant` message.

Read the question, retrieved documents, and target in the first example from `check`.
Questions with missing supporting documents are excluded with a reason.

See [data/README.md](examples/data/README.md) for data authoring rules.

---

## Read Failed Responses in the Run Record

`runs/README.md` collects the experiment table.
`runs/run-01/README.md` includes targets and actual responses.

Choose a failure kind with substantial lost points and one affected question.
Check its facts and sources in `src/shared/data/corpus.json`.

```powershell
uv run chat 1
```

Ask the same question, compare the reply, and exit with `/bye`.

---

## Change Training Data Based on the Failure

| Observation | Data to try |
|---|---|
| Missing supporting document during retrieval | A question using words from the document |
| Invalid response format | Examples with valid JSON targets |
| Answering an unsupported question | Unsupported questions with abstention targets |
| Missing facts or sources | Examples pairing facts with supporting documents |

Choose one direction, such as editing, adding, or removing examples.
Changing several directions together makes the cause harder to identify.

---

## Retrain with the Same Settings After Editing Data

```powershell
uv run check
uv run train "one training data change"
```

Replace the memo with the actual change and its reason.
Ensure question and answer IDs match.

Read the change list from `check` and fix errors before training.
Leave the harness as is, and change the training settings (`training.toml`) in a different run from the questions.

---

## Compare Overall Scores and Individual Responses

```powershell
uv run compare 1 2
```

Check whether the targeted failure kind lost fewer points.
`compare` shows public scores overall and by category. Read valid scores in the run table.
For regressions, compare the actual responses from both runs in the file under `outputs/compare/`.

An asterisk in the table marks a changed evaluation set.
Use unexpected results to choose the next change.

---

## Score Changes Include Data Effects and Training Variation

Training again with the same data and settings can produce slightly different results.
Repeat experiments to assess small differences.

If training covers the same facts in different wording,
read evaluation scores as performance on new wording of learned facts.

Use targets, actual responses, and sources to explain
what improved and what still needs work.

---

## Select the Model and Record from the Same Run

Read memos, scores, and data changes in `runs/README.md`.
The selected run has these files.

| Submission item | Location |
|---|---|
| GGUF model | `outputs/wku-run-NN/wku-run-NN.gguf` |
| Model card | `runs/run-NN/README.md` |
| Experiment records and data | `runs/`, `data/` |

Upload the model and model card to Hugging Face or Ollama.
Commit the data and the harness to your own GitHub repository.
Do not commit `runs/`; summarize its records in your report.

---

## Verify the Downloaded Model

1. Set the harness `MODEL` to the name the instructor can download.
2. Download the uploaded model with `ollama pull`.
3. Run `uv run verify` to compare its GGUF hash and scores with the record.
4. Push your repository and submit its URL and commit ID.

Investigate any file or score differences.
See [submission instructions](examples/submission.md) for upload and transfer steps.

---

## Explain the Difference Between the First and Revised Runs

Make the first run with the provided data and test one change.

- Which questions changed, and why?
- How did the actual scores and responses compare with your expectation?
- What will you check in the next run?

Continue the same workflow after class.
The records in `runs/` provide evidence for the final assignment report.
