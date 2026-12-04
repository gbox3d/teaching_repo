---
marp: true
theme: default
paginate: true
---

<!-- _class: lead -->

# Block 1 · 20 min talk
## One Lap of the Kit: Check, Train, Evaluate

---

## 0–3 min · The Task

Edit questions → check with `ex01` → (new `MODEL` name) → train and register with `ex02` → evaluate with `ex03` → pick the next questions to add from the failure-kind table.

This sequence is one lap of the kit (the uv project in `examples/`). In this block, run one lap with the provided questions and `MODEL` unchanged. Compare the model before training (`wku-base`, registered in the pre-class setup) with the first model (`wku-lora-01`) on the same validation questions, and pick the one failure kind with the most lost points. The first model and the first failure-kind table carry over to Blocks 2 and 3 as the baseline for comparison.

Week 14's `uv run ex02` and `uv run evaluate` (public evaluation) are `uv run ex03` with `QUESTION_SET = "public"` in this kit, and Week 14's `uv run ex01` (chat) is `uv run chat`. This kit's `ex01` and `ex02` share only their names with Week 14 and do different jobs.

---

## 3–6 min · What Students Edit and What the Kit Handles

| What students edit | What the kit handles |
|---|---|
| Training questions in `data/` (the main work) | `ex01`: check the questions, preview the training examples |
| `EPOCHS`, `LEARNING_RATE`; `MODEL` in the harness | `ex02`: training → merge → GGUF conversion → registration |
| `COMPARE_WITH`, `QUESTION_SET` | `ex03`: scoring with the Week 14 evaluator, failure-kind table |

The harness is the code around the model (retrieval → building messages → model call → post-processing), kept in a single file (`src/student_bot/__init__.py`). Its `MODEL` is the name of the model you are building and using now. The rest of the harness and quantization are optional.

Do not edit the library `src/botkit/` or `src/shared/`, the copy of Week 14's package (evaluator, reference material). There are no command-line options and no `.env`. Edit the constants at the top of the source and run the same command again.

---

## 6–9 min · Three Question Sets and One Question

| Set | Location | Questions | Used for |
|---|---|---|---|
| `train` | `data/` | 40 sample questions | `ex02` training |
| `valid` | `data/` | 20 sample questions | Default for `ex03` evaluation; kept out of training |
| `public` | `src/shared/data/` | 20 | Copy of Week 14's 20 public questions; not edited |

Each set is a pair of a question file and an answer file, such as `train_questions.json` and `train_answers.json`. In `data/`, one question is one line in the question file (`id`, `category`, `question`) plus the line with the same `id` in the answer file (`expected`, `sources`, `abstain`, `fact_sources`).

All three sets share the same format, and the categories are `fact`, `composite`, and `unknown`. Final performance is measured on hidden questions of the same format with the same evaluator (Week 14 assignment brief).

---

## 9–12 min · Build Training Examples from the Conversations the Harness Sends

```python
documents = student_bot.retrieve(question["question"])
conversation = student_bot.messages(question["question"], documents)
rows.append({"messages": conversation
             + [{"role": "assistant", "content": target(item)}]})
```

Training questions are the question/answer JSON in `data/`, and a training example is one conversation built from a training question. For each question, `sft_rows` in `botkit.data` builds the same conversation as the real request with the harness's `retrieve` and `messages`, then appends the answer JSON as the assistant message.

A question whose retrieval results lack a source document is left out of training, and the reason is printed. Teaching the answer with a conversation that lacks the source trains the model to make up answers that are not in the documents. Of the 40 sample questions, `train-25` is left out, so there are 39 training examples.

---

## 12–15 min · One ex02 Command Runs Five Stages

```text
[1/5] 학습 문항 검사와 학습 예시 만들기
[2/5] LoRA 학습
[3/5] 병합
[4/5] GGUF 변환 (f16)
[5/5] Ollama 등록: wku-lora-01
```

The block above shows the output format (stage title lines only). `[1/5]` checks the training questions and builds the training examples. `uv run ex02` runs Week 7's training (`학습`), merge (`병합`), GGUF conversion (`변환`), and registration (`등록`) in one command. It trains the base model `Qwen/Qwen2.5-0.5B-Instruct` under the harness's `MODEL` name, registers it with Ollama, and ends with the "values to record" (`기록할 값`).

At the start, it checks the name format, the base model and converter, Ollama, and 4 GB of free disk space. If a check fails, it prints a message and stops. The baseline is an NVIDIA GPU with 8 GB of VRAM; without a GPU, training runs slowly on the CPU. Measured values are in the examples guide under [Reference PC Measurements](examples/README.md#기준-pc-실측).

---

## 15–18 min · ex03 Swaps Only the Model in the Same Harness

```text
===== wku-base =====
[valid-xx] fact  점수 n  status=…  실패: …
    질문 …
    정답 …
    응답 …
```

The block above shows the output format (`점수` = score, `실패` = failure). For each model, the question lines, the means, and the failure-kind table repeat, and the comparison table and the "values to record" (`기록할 값`) come at the end. The `질문` (question) and `정답` (expected answer) lines appear only for failed questions. A response with a broken format still appears as written on the `응답` (response) line.

`uv run ex03` scores the models in `COMPARE_WITH = ["wku-base"]` and the harness's `MODEL` in turn on the questions of `QUESTION_SET = "valid"`. `answer()` reads the global `MODEL` on every call, so the worker swaps only this value. Retrieval, system instructions, post-processing, and the Week 14 evaluator (30 seconds per question, 120 seconds for warm-up) are the same for every model.

---

## 18–20 min · Lab Handoff

1. `uv run ex01`: read the question counts per set, the excluded question, and the first training example.
2. `uv run ex02`: run it with the questions and `MODEL` unchanged. While it runs, read the harness and the `ex02` source.
3. `uv run ex03`: score `wku-base` and `wku-lora-01`, then pick the failure kind with the most lost points and one of its questions.
4. `uv run chat`: ask that question again. Copy the "values to record" (`기록할 값`) of `ex02` and `ex03` to the record sheet.

Run the commands in `examples/`, where `pyproject.toml` is. Do not download models during class ([pre-class setup](examples/README.md#설치와-수업-전-준비)). `chat` does not send earlier turns to the model. It skips empty lines and ends with `/bye` or Ctrl+C.

[Block 1 lab](lab.md#1교시--키트-한-바퀴-점검학습평가). Lab: 30 minutes; break: 10 minutes.

---

<!-- _class: lead -->

# Block 2 · 20 min talk
## Adding Training Questions from Failure Kinds

---

## 0–3 min · The Task

Failure-kind table → one kind to target → add training questions → `ex01` → new `MODEL` name → `ex02` → `ex03`.

Target the one kind with the most lost points in the failure-kind table from Block 1, add training questions for it, and build the second model, `wku-lora-02`. Compare `wku-base`, `wku-lora-01`, and `wku-lora-02`, all scored on the same validation questions. What you decide is the failure kind to target and the questions to add.

The questions you added, the reasons for adding them, and the comparison table of the three models carry over to Block 3.

---

## 3–6 min · Split Lost Points into Seven Kinds

| `ex03` label | Meaning | Lost points counted |
|---|---|---|
| `시간 초과` | Timeout (`status=timeout`) | 100 |
| `실행 오류` | Run error (`status=error`) | 100 |
| `형식 오류` | Format error (`status=invalid_response`) | 100 |
| `답변 불가인데 답함` | Unanswerable question that did not score 100 | 100 |
| `답할 수 있는데 거절` | Refused an answerable question (`abstain=true`) | 100 |
| `사실 누락·불필요한 답` | Answer F1 below 1 (missing or extra facts) | 80 − `answer_points` |
| `출처 누락·불필요한 출처` | Source F1 below 1 (missing or extra sources) | 20 − `source_points` |

If no fact is correct, all the lost points go to `사실 누락·불필요한 답`. In the failure-kind table of `ex03`, the seven rows of "points taken from the overall mean" (`전체 평균에서 빠진 점수`) add up to 100 minus the overall mean.

---

## 6–9 min · Each Failure Kind Calls for Different Training Questions

| `ex03` label | Meaning | Training questions to add |
|---|---|---|
| `형식 오류` | Format error | Questions shaped like the failed one |
| `답변 불가인데 답함` | Unanswerable, answered | `unknown` questions on different topics |
| `답할 수 있는데 거절` | Answerable, refused | `fact` questions about that document's facts |
| `사실 누락·불필요한 답` | Missing or extra facts | The same fact reworded; `composite` questions |
| `출처 누락·불필요한 출처` | Missing or extra sources | `composite` questions with 2+ source documents |
| `시간 초과`, `실행 오류` | Timeout, run error | None; an environment problem ([Troubleshooting](examples/README.md#막히는-곳)) |

The table gives directions only; the effect is known only after you retrain and score with `ex03`. For format errors, first check the training example count and `EPOCHS`; for refusals, also check whether the `unknown` share is too high.

---

## 9–12 min · One Question Is One Question Line and One Answer Line

```json
{"id": "train-26", "category": "composite",
 "question": "유일학림 개설 연도와 원광대학교 교조를 함께 적어 주세요."}
{"id": "train-26", "expected": [["1946", "1946년"], ["봉황"]],
 "sources": ["wku-history", "wku-symbols"], "abstain": false,
 "fact_sources": ["wku-history", "wku-symbols"]}
```

The two entries are in `train_questions.json` and `train_answers.json`, one line each, under the same `id`. The question reads "Write down the year 유일학림 opened and Wonkwang University's school bird together." (`유일학림` = the school the university started as, `1946년` = the year 1946, `봉황` = phoenix).

`expected` holds one alias group per fact, and `fact_sources` lists the source document ids in the same order. The first alias is the answer the model learns to output as written. In an `unknown` question, the three arrays are empty and `abstain` is `true`. [Question writing rules](examples/data/README.md#문항을-더하는-순서)

---

## 12–15 min · Keep Evaluation Questions Out of the Training Questions

```text
[train] n문항 · 오류 n건, 경고 n건
  오류 [train-xx] 평가 문항과 같은 질문: …
  경고 [train-xx] 평가 문항과 거의 같은 질문(유사도 n): …
```

The block above shows the output format (`문항` = questions). `uv run ex01` checks the training questions against the validation questions and the 20 public questions. An identical question is an error (`오류`), and a sentence similarity (`유사도`) of 0.85 or higher is a warning (`경고`). If the training questions have an error, `ex02` does not start.

Evaluation questions are the validation questions, the 20 public questions, and the hidden questions. Scoring again on trained questions raises the score because the model memorized the questions and answers. That score does not show whether the model improved on the hidden evaluation.

`ex01` cannot catch overlapping topics. For `unknown`, keep the training topics and the validation topics apart, and also avoid the topics of public questions 17 to 20. [Question writing rules](examples/data/README.md#지킬-규칙)

---

## 15–18 min · Demo: Fix the Excluded Question and Check with ex01

On the instructor's PC, run `uv run ex01` before and after editing the question of `train-25` and point out:

- Before the edit: `제외 train-25: 검색 결과에 wku-symbols 없음` (excluded: `wku-symbols` is not in the retrieval results; 39 training examples)
- Cause: the source document `wku-symbols` did not make it into the 3 documents (`TOP_K = 3`) that share the most words and two-character pieces with the question
- The edit: reword the question in `data/train_questions.json` so that it shares more words with the source document (leave the answer line as it is)
- After the edit: `학습 예시 40건, 제외 0건` (40 training examples, 0 excluded), with 0 errors and 0 warnings on the set lines

---

## 18–20 min · Lab Handoff

1. Edit the question of `train-25` and confirm 0 excluded in `uv run ex01`.
2. Choose one failure kind to target and add at least three training questions. Write down why you added them, and fix the errors and warnings with `ex01`.
3. Change `MODEL` in the harness to `"wku-lora-02"` and run `uv run ex02`.
4. Add `"wku-lora-01"` to `COMPARE_WITH` in `ex03`, run `uv run ex03`, and copy the comparison table to the record sheet.

Add one line each to the question file and the answer file under the same `id`. The last question line must not end with a comma. If you do not change `MODEL`, `ex02` prints `이미 Ollama에 등록된 이름입니다: …` (this name is already registered with Ollama) and stops.

[Block 2 lab](lab.md#2교시--실패-종류에서-학습-문항-더하기). Lab: 30 minutes; break: 10 minutes.

---

<!-- _class: lead -->

# Block 3 · 20 min talk
## Retraining and Recording with the Public Questions

---

## 0–3 min · The Task

Add or edit questions → `ex01` → new `MODEL` name → `ex02` → `QUESTION_SET = "public"` → `ex03` → record.

Look at the Block 2 results, add or edit questions, and train the third model, `wku-lora-03`. Then score all the models so far in one run on Week 14's 20 public questions. In the public-question comparison table, compare `wku-base` with the trained models.

The records to keep are the public-question comparison table, the GGUF sha256, and the harness sha256. The sample training questions are only a subset. Keep adding questions after class in the same order.

---

## 3–6 min · To Retrain, Edit Only the MODEL Line

```python
MODEL = "wku-lora-03"  # change to a new name every time you retrain
```

This one line at the top of the harness (`src/student_bot/__init__.py`) is the only place that sets the name. `ex02` has no name constant, and `ex02`, `ex03`, and `chat` all read this line. The name starts with a lowercase letter or a digit and uses only lowercase letters, digits, dots, underscores, and hyphens.

If the name is already registered, `ex02` stops without overwriting it. The earlier model stays, so add its name to `COMPARE_WITH` in `ex03` and score it alongside. When you add training questions, the number of steps grows with them according to `EPOCHS` (default 3).

Each name leaves a GGUF and an adapter in `outputs/<name>/`, and Ollama keeps a copy as well. To delete a model, run `ollama rm <name>` and then delete the `outputs/<name>` folder. Keep `wku-base`.

---

## 6–9 min · Break Down Why the Score Went Up

| Questions to look at | What they ask |
|---|---|
| Most `fact` and `composite` questions | Trained facts in unseen wording |
| valid-04, valid-05, valid-09, valid-12 | Facts that are not in the sample training questions |
| `unknown` | Topics that differ between training and validation |

The sample training questions also ask, in different wording, the facts that the public questions ask. So read the public-question score like the first row as well. The second row, read on its own, gives a rough idea of whether training also works on unseen facts (only four questions, so read it as a trend).

Retraining with the same questions and settings can still give slightly different results. On the reference PC (Windows 11, RTX 5060 8 GB, torch 2.11.0+cu128), two training runs on the same sample questions on 2026-12-03 gave mean losses of 0.1184 and 0.1193 ([Reference PC Measurements](examples/README.md#기준-pc-실측)). Do not treat a small score difference as an improvement.

---

## 9–12 min · Public-Question Comparison Table and Values to Record

```text
비교 표 (public 20문항, 100점 만점)
| 모델 | 전체 | fact | composite | unknown | 형식 오류 문항 |
|---|---:|---:|---:|---:|---:|
| wku-base | n | n | n | n | n |
| wku-lora-03 | n | n | n | n | n |
```

Output labels: `비교 표` = comparison table, `20문항` = 20 questions, `100점 만점` = out of 100 points, `모델` = model, `전체` = overall, `형식 오류 문항` = questions with a format error.

The block above shows the output format. With `QUESTION_SET = "public"`, the models in `COMPARE_WITH` and the harness's `MODEL` are scored on Week 14's 20 public questions. Copy the overall, `fact`, `composite`, and `unknown` values of the comparison table as they are into the experiment table of the Week 14 report template.

The "values to record" (`기록할 값`) list the run time, the question set, the harness sha256, each model's overall mean and Ollama ID, and the Ollama version. Copy the GGUF sha256 from the `기록할 값` of `ex02`.

---

## 12–15 min · The Harness and the Model Are a Pair

| What you changed in the harness | Input the model receives | What to do next |
|---|---|---|
| `TOP_K`, `SYSTEM_PROMPT` | Changes | Start again from `ex02` with a new `MODEL` name |
| `postprocess()` | Stays the same | Score with `ex03` without retraining |

Training examples are also built with the harness's `retrieve` and `messages`. So if you change `TOP_K` or `SYSTEM_PROMPT`, the model receives input that differs from what it saw in training. If a training example exceeds 1024 tokens, `ex02` prints a message and stops.

`ex03` scores the earlier models in `COMPARE_WITH` with the current harness as well. The harness sha256 in the "values to record" (`기록할 값`) is computed from the harness file used in that run, and it changes even if you change only the `MODEL` line.

---

## 15–18 min · Optional: Post-Processing and Quantization

| Option | What to do | Then |
|---|---|---|
| Post-processing | Edit `postprocess()` in the harness | `uv run ex03` |
| Quantization | `uv run ex04` | Add the new name to `COMPARE_WITH`, then `uv run ex03` |

Neither option retrains the model. `postprocess()` turns the text the model wrote into the dictionary of the response contract. By default it reads the text as JSON, and if that fails, it passes the original text to the evaluator unchanged.

`ex04` (`QUANTIZATION = "q8_0"`) builds a q8_0 model from the trained adapter and registers it under a name such as `wku-lora-03-q80`. On the reference PC (Windows 11, RTX 5060 8 GB, Ollama 0.40.17) on 2026-12-03, the q8_0 GGUF was 531 MB (f16 was 994 MB), and the answer to one validation question differed from f16. So score it again on the same questions.

---

## 18–20 min · Lab Handoff

1. Look at the Block 2 results, add or edit training questions, and check them with `uv run ex01`.
2. Change `MODEL` to `"wku-lora-03"` and run `uv run ex02`.
3. Add `"wku-lora-02"` to `COMPARE_WITH`, set `QUESTION_SET = "public"`, and run `uv run ex03`.
4. Copy the comparison table and the "values to record" (`기록할 값`) to the record sheet. If time remains, edit `postprocess()` or run `uv run ex04` (optional).

Do not edit the public questions, and keep them out of the training questions. Fine-tuning is not a requirement of the assignment, and the method is your choice. Submit the model on Hugging Face or Ollama and the harness on GitHub ([submission steps](examples/README.md#제출-준비)).

[Block 3 lab](lab.md#3교시--다시-학습하고-공개-문항으로-기록하기). Lab: 30 minutes; break: 10 minutes.
