---
marp: true
theme: default
paginate: true
---

<!-- _class: lead -->

# Block 1 · 20 min talk
## One Lap of the Template: Make and Read One Run

---

## 0–3 min · The Task

Edit training questions → `uv run check` → `uv run train "memo"` → read the comparison → edit again.

This sequence is one lap of the assignment template (the uv project in `examples/`), and one lap is one run. In this block, leave the questions as they are and run one lap to make the first run (`run-01`). Compare it with the baseline record made in the pre-class setup (`run-00`, the model before training), and pick the one failure kind with the most lost points.

`run-01` and its record carry over to Blocks 2 and 3 as the baseline for comparison. The final assignment must be done with this template. It repeats the same lap, and the report is written from the records collected in `runs/`.

---

## 3–6 min · Students Edit the Training Questions

| What students do | What the template handles |
|---|---|
| Edit the training questions in `data/` (the main work) | `check`: check the questions, preview the training examples |
| Write what changed as the memo of `train` | `train`: training → registration → scoring → record → comparison |
| Read the comparison and decide the next questions | `compare`, `chat`: compare records, chat |
| At submission, change the `MODEL` line in the harness | `verify`: match the uploaded model against the run record |

Leave the training settings (`EPOCHS` and others) and the harness (retrieval → building messages → model call → post-processing) as they are. Only when the data alone changes can you say that a score difference came from the data.

Do not edit the library `src/botkit/` or `src/shared/`, the copy of Week 14's package (evaluator, reference material). There are no command-line options and no `.env`. The only things you type after a command are the memo for `train`, run numbers for `compare` and `chat`, and an Ollama model name for `chat`.

---

## 6–9 min · Three Question Sets and the Run Records

| Set | Location | Questions | Used for |
|---|---|---|---|
| `train` | `data/` | 40 sample questions | Training; students edit it |
| `valid` | `data/` | 20 sample questions | Scored in every run; kept out of training |
| `public` | `src/shared/data/` | 20 | Scored in every run; copy of Week 14's 20 public questions |

When `train` finishes, `runs/run-NN/` holds the model card (`README.md`), the full results (`result.json`), and a copy of the training and validation questions at that time (`data/`), and the experiment table in `runs/README.md` gains a row. The run's model is registered with Ollama as `wku-run-NN`.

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

## 12–15 min · One train Command Runs Six Stages

```text
run-01 시작: 모델 wku-run-01, 메모 sample questions as is
[1/6] 문항 검사와 학습 예시 만들기
[2/6] LoRA 학습
[3/6] 병합
[4/6] GGUF 변환 (f16)
[5/6] Ollama 등록: wku-run-01
[6/6] 평가와 기록: valid, public
```

The block above shows the output format (stage title lines only). `uv run train` runs Week 7's training (`학습`), merge (`병합`), GGUF conversion (`변환`), and registration (`등록`), followed by scoring with the Week 14 evaluator and recording (`평가와 기록`), in one command. The run number is the one after the largest number in `runs/`.

At the start, it checks the base model and converter, Ollama, and 4 GB of free disk space. If a check fails, it prints a message and stops. The baseline is an NVIDIA GPU with 8 GB of VRAM; without a GPU, training runs slowly on the CPU. Measured values are in the template guide under [Reference PC Measurements](examples/README.md#기준-pc-실측).

---

## 15–18 min · The Comparison with the Previous Run Comes Right Away

```text
===== run-00 → run-01 =====
학습 문항: 바뀐 것 없음
| 세트 | 범주 | run-00 | run-01 | 차이 |
| valid | 전체 | n | n | +n |
valid 문항별: 오름 n, 내림 n, 같음 n
  내림 [valid-xx] fact n → n
      질문 …
  오름 [valid-xx] composite n → n
```

The block above shows the output format (selected lines; `학습 문항` = training questions, `바뀐 것 없음` = no change, `오름` = up, `내림` = down, `같음` = same). The set and category table shows both runs' means and the difference, and the per-question lines list the questions whose score changed. A question that went down also shows the question, the expected answer, and both runs' responses. The failure-kind table and the responses of failed questions are in `runs/run-01/README.md`. Scoring plugs only the run's model name into the harness; retrieval, system instructions, post-processing, and the Week 14 evaluator (30 seconds per question, 120 seconds for warm-up) are the same for every run.

---

## 18–20 min · Lab Handoff

1. `uv run check`: read the question counts per set, the excluded question, and the first training example.
2. `uv run train "sample questions as is"`: run it with the questions unchanged. While it runs, read the four functions of the harness.
3. Read the experiment table and the `run-00` → `run-01` comparison, then in `runs/run-01/README.md` pick the failure kind with the most lost points and one of its questions.
4. `uv run chat`: ask that question again. Fill in the prediction and observation table.

Run the commands in the template root, where `pyproject.toml` is. Do not download models during class ([pre-class setup](examples/README.md#설치와-준비)). `chat` does not send earlier turns to the model. It skips empty lines and ends with `/bye` or Ctrl+C.

[Block 1 lab](lab.md#1교시--과제-틀-한-바퀴-run-하나-만들고-읽기). Lab: 30 minutes; break: 10 minutes.

---

<!-- _class: lead -->

# Block 2 · 20 min talk
## Changing Training Questions from Failure Kinds

---

## 0–3 min · The Task

Failure-kind table → one kind to target → change training questions → `check` → `train` → read the comparison.

In this block you make two runs. `run-02` only fixes the question of `train-25`, which was left out of training, and `run-03` adds at least three training questions aimed at the failure kind you picked in Block 1. Change one thing per run so that you can tell which change a score difference came from.

In the comparison of the two runs, read whether the points lost to the targeted kind went down and whether any question's score dropped. Block 3 starts from that result.

---

## 3–6 min · Split Lost Points into Seven Kinds

| Label | Meaning | Lost points counted |
|---|---|---|
| `시간 초과` | Timeout (`status=timeout`) | 100 |
| `실행 오류` | Run error (`status=error`) | 100 |
| `형식 오류` | Format error (`status=invalid_response`) | 100 |
| `답변 불가인데 답함` | Unanswerable question that did not score 100 | 100 |
| `답할 수 있는데 거절` | Refused an answerable question (`abstain=true`) | 100 |
| `사실 누락·불필요한 답` | Answer F1 below 1 (missing or extra facts) | 80 − `answer_points` |
| `출처 누락·불필요한 출처` | Source F1 below 1 (missing or extra sources) | 20 − `source_points` |

If no fact is correct, all the lost points go to `사실 누락·불필요한 답`. In the failure-kind table of the run record, the seven rows of "points taken from the overall mean" (`전체 평균에서 빠진 점수`) add up to 100 minus the overall mean.

---

## 6–9 min · Each Failure Kind Calls for Different Training Questions

| Label | Meaning | Training questions to change |
|---|---|---|
| `형식 오류` | Format error | Questions shaped like the failed one |
| `답변 불가인데 답함` | Unanswerable, answered | `unknown` questions on different topics |
| `답할 수 있는데 거절` | Answerable, refused | `fact` questions about that document's facts |
| `사실 누락·불필요한 답` | Missing or extra facts | The same fact reworded; `composite` questions |
| `출처 누락·불필요한 출처` | Missing or extra sources | `composite` questions with 2+ source documents |
| `시간 초과`, `실행 오류` | Timeout, run error | None; an environment problem ([Troubleshooting](examples/README.md#막히는-곳)) |

The table gives directions only; the effect is known only after you make another run. For format errors, first check whether there are too few training examples; for refusals, also check whether the `unknown` share is too high.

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

The block above shows the output format (`문항` = questions). `uv run check` checks the training questions against the validation questions and the 20 public questions. An identical question is an error (`오류`), and a sentence similarity (`유사도`) of 0.85 or higher is a warning (`경고`). If the training questions have an error, `train` does not start.

Evaluation questions are the validation questions, the 20 public questions, and the hidden questions. Scoring again on trained questions raises the score because the model memorized the questions and answers. That score does not show whether the model improved on the hidden evaluation.

`check` cannot catch overlapping topics. For `unknown`, keep the training topics and the validation topics apart, and also avoid the topics of public questions 17 to 20. [Question writing rules](examples/data/README.md#지킬-규칙)

---

## 15–18 min · Demo: Fix the Left-Out Question and Run check

On the instructor's PC, run `uv run check` before and after editing the question of `train-25` and point out:

- Before the edit: `제외 train-25: 검색 결과에 wku-symbols 없음` (excluded: `wku-symbols` is not in the retrieval results; 39 training examples)
- Cause: the source document `wku-symbols` did not make it into the 3 documents (`TOP_K = 3`) that share the most words and two-character pieces with the question
- The edit: reword the question in `data/train_questions.json` so that it shares more words with the source document (leave the answer line as it is)
- After the edit: `학습 예시 40건, 제외 0건` (40 training examples, 0 excluded) and `학습 문항: 고침 1(train-25)` (training questions: 1 edited) under `마지막 run(run-01) 이후 바뀐 문항` (changes since the last run)

---

## 18–20 min · Lab Handoff

1. Edit the question of `train-25`, confirm 0 excluded in `uv run check`, and run `uv run train "fix train-25 question"` (`run-02`).
2. While it runs, choose one failure kind to target and add at least three training questions. Fix the errors and warnings with `check`.
3. Write the targeted kind and what you changed in the memo, then run `uv run train` (`run-03`).
4. Read the `run-02` → `run-03` comparison and `uv run compare 1 3`.

Add one line each to the question file and the answer file under the same `id`. The last question line must not end with a comma. `train` reads the questions when it starts, so editing `data/` while it runs does not affect that run.

[Block 2 lab](lab.md#2교시--실패-종류에서-학습-문항-바꾸기). Lab: 30 minutes; break: 10 minutes.

---

<!-- _class: lead -->

# Block 3 · 20 min talk
## Changing Questions, Comparing Runs, and Choosing One to Submit

---

## 0–3 min · The Task

Read the questions that went down → decide one change → `check` → `train` → choose a run from the experiment table → `verify`.

Look at the questions whose score dropped in `run-03`, then edit or remove training questions to make `run-04`. Next, compare the runs so far in the experiment table, choose the run to submit, and practice the pre-submission check with `verify`.

Uploading the model happens after class, following the submission guide. The final assignment is to repeat this lap as often as needed and then choose the run to submit.

---

## 3–6 min · Guess the Cause from the Questions That Went Down

```text
valid 문항별: 오름 n, 내림 n, 같음 n
  내림 [valid-xx] fact n → n
      질문 …
      정답 …
      run-02 응답 …
      run-03 응답 …
```

The block above shows the output format (`질문` = question, `정답` = expected answer, `응답` = response). `uv run compare` compares the last two runs, and `uv run compare 2 3` compares the two runs you name. A question that went down shows the question, the expected answer, and both runs' responses.

Compare the two responses and guess the cause. Check whether the model answered a different fact on a question similar to the added ones, learned to refuse too much and refused answerable questions, or broke the format. The next run tells you whether the guess was right.

---

## 6–9 min · Each Kind of Change Has Its Own Check

| Change | When to choose it | What to look at in the next run |
|---|---|---|
| Edit | It answered a different fact on a similar question | Whether the dropped question comes back up |
| Add | The targeted failure kind did not shrink | The points lost to that kind |
| Remove | Added questions pulled other questions down | Whether the dropped questions recover while the targeted kind stays down |
| Rerun as is | The difference is too small to tell from noise | How much the score moves on the same data |

To remove a question, delete the line with the same `id` from both the question file and the answer file. Check that `마지막 run 이후 바뀐 문항` (changes since the last run) in `check` lists only what you changed, then run `train` and write the change and the reason in the memo.

---

## 9–12 min · Break Down Why the Score Went Up

| Questions to look at | What they ask |
|---|---|
| Most `fact` and `composite` questions | Trained facts in unseen wording |
| valid-04, valid-05, valid-09, valid-12 | Facts that are not in the sample training questions |
| `unknown` | Topics that differ between training and validation |

The sample training questions also ask, in different wording, the facts that the public questions ask. So read the public-question score like the first row as well. The second row, read on its own, gives a rough idea of whether training also works on unseen facts (only four questions, so read it as a trend).

Retraining with the same questions and settings still gives slightly different results. On the reference PC (Windows 11, RTX 5060 8 GB, torch 2.11.0+cu128), three training runs on the same sample questions gave mean losses of 0.1184, 0.1193, and 0.1192 ([Reference PC Measurements](examples/README.md#기준-pc-실측)). Do not treat a small score difference as an improvement.

---

## 12–15 min · Choose the Run to Submit from the Experiment Table

```text
| run | 메모 | 학습 문항 | 바뀐 학습 문항 | 학습 예시 | loss | valid | public |
| run-00 | 학습 전 기본 모델 | - | - | - | - | n | n |
| run-01 | sample questions as is | 40 | 없음 | 39 | n | n | n |
| run-02 | fix train-25 question | 40 | 고침 1 | 40 | n | n | n |
| run-03 | … | n | +n | n | n | n | n |
```

The block above shows the format of the experiment table in `runs/README.md` (`메모` = memo, `학습 문항` = training questions, `바뀐 학습 문항` = changed training questions, `학습 예시` = training examples, `없음` = none, `고침` = edited). A `*` after a score means that set's questions differ from the previous run, so the scores cannot be compared directly. Below the table, each run has a row of scores per set and category.

Choose a run that is high on both valid and public rather than one that is high on only one set. The final score is measured on hidden questions of the same format. Copy each run's memo, training-question count, valid and public scores, and the public fact, composite and unknown scores into the per-run table of the Week 14 report template.

---

## 15–18 min · verify Matches the Uploaded Model Against the Run Record

```text
하네스의 MODEL: hf.co/<사용자>/<저장소>
GGUF sha256: …
run 기록과 대조: run-03의 GGUF와 같습니다.
| 세트 | 지금 잰 점수 | run-03 기록 | 차이 |
| valid | n | n | +0.00 |
| public | n | n | +0.00 |
```

The block above shows the output format (selected lines; `하네스의` = the harness's, `run 기록과 대조` = matched against the run records, `지금 잰 점수` = score measured now, `기록` = record, `차이` = difference). `verify` matches the file sha256 of the model pulled under the harness's `MODEL` against the run record's GGUF, then scores it again on the same questions and compares with the record. Ollama IDs change when a model is pushed and pulled, so they are not used for matching.

To submit, upload the chosen run's GGUF and model card (`runs/run-NN/README.md`) to Hugging Face or Ollama, change `MODEL` to the download name, run `verify`, then commit and push ([submission guide](examples/submission.md)).

---

## 18–20 min · Lab Handoff

1. Read the questions that went down in `run-03` with `uv run compare` and decide one change.
2. Edit or remove training questions, check them with `uv run check`, and run `uv run train` (`run-04`).
3. Compare the runs with the experiment table and `uv run compare 1 4`, then choose the run to submit.
4. Change `MODEL` to the chosen run's name (for example `"wku-run-04"`) and run `uv run verify`.

Do not edit the public questions, and keep them out of the training questions. You may delete unused runs' models with `ollama rm`, but keep the records in `runs/`. Submit the model on Hugging Face or Ollama, and your template-made repository with the training questions, `runs/` and the `MODEL` line on GitHub ([submission guide](examples/submission.md)).

[Block 3 lab](lab.md#3교시--문항을-바꿔-견주고-낼-run-고르기). Lab: 30 minutes; break: 10 minutes.
