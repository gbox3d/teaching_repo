---
marp: true
theme: default
paginate: true
header: "Open Source AI Applications · Week 15"
footer: "Final exam (essay question bank)"
---

# Week 15
## Final exam — essay question bank

Review weeks 1–14 with a 13-question essay bank, then take a 30-minute individual exam on two of those questions.

Blocks 1–2: review (not graded)
Block 3: 30-minute exam

---

## This week's flow

| Block | Content | What to keep |
|---|---|---|
| Block 1 · Review 1 | Draft answers for Q01–Q07 (weeks 1–7) | Your answer drafts |
| Block 2 · Review 2 | Draft answers for Q08–Q13 (weeks 9–14) | Your answer drafts |
| Block 3 · Final exam | 30-minute exam | Answers submitted to the LMS assignment |

The chatbot assignment is graded separately, after its submission deadline.

---

<!-- _class: lead -->

# Block 1 · Review 1
## Exam format and Q01–Q07

---

## Exam format

| Item | Detail |
|---|---|
| Scope | Weeks 1–14 (week 8 was the midterm, no question) |
| Question bank | 13 public essay questions |
| Exam | Two questions from the bank, word for word. Which ones is not announced |
| Time and points | 30 minutes, 15 points per question, 30 in total |
| Answers | The input box of the week 15 LMS assignment |

[Essay question bank](question_bank.md)

---

## Exam rules

- Open book: textbook, your own notes, web search, AI tools, personal laptop, smart AI glasses are all allowed
- Forbidden: talking to others, exchanging screens or files
- Questions: meaning of the text and submission problems only. No hints about the answer

AI is allowed. Grading checks whether ①②③ are correct and grounded in the class examples.

---

## Reading a question

Every question has the same shape.

1. What to explain: "Explain what tool calling is"
2. What to write, ①②③: each item is graded separately
3. Evidence: that week's class example (file name, command, output)

Number your answer ①②③ and write 5–10 lines per question.

---

## Grading — 5, 3, or 0 points per item

| Points | Criterion |
|---:|---|
| 5 | Answers exactly what is asked, with a class example as evidence |
| 3 | Partly correct, or a general statement not tied to a class example |
| 0 | Wrong, answers a different item, or empty |

Model answers and grading points are not published. [Rubric](rubric.md)

---

## Shape of an answer — an example outside the bank

For "Explain what `ollama ps` shows":

- Claim: the models loaded in memory now, their size, and the CPU/GPU split
- Evidence: in week 4, after `ollama run qwen3.5:2b`, `ollama ps` showed a `100% GPU` line
- Summary: use it to check whether a model runs on the GPU

Claim → class example as evidence → one-line summary.

---

## Block 1 lab

- Pick three of Q01–Q07 and write ①②③ answers in a text editor
- Check the files and commands you cite in that week's `examples/`
- Look up unknown items in that week's README and lab sheet

[Lab sheet](lab.md) · 10 min break after the 30 min lab.

---

<!-- _class: lead -->

# Block 2 · Review 2
## Q08–Q13 and the exam-day steps

---

## Q08–Q13 scope

| Question | Week | Topic |
|---|---|---|
| Q08 | 9 | Streamlit reruns and session_state |
| Q09 | 10 | The model's call proposal and the program's validation |
| Q10 | 11 | A fair comparison of two models |
| Q11 | 12 | Tool-calling training data and LoRA |
| Q12 | 13 | Classifying control failures and where to fix them |
| Q13 | 14 | Scoring in the chatbot public evaluation |

---

## Pairs to keep apart

- RAG ↔ LoRA training
- The model's call proposal ↔ the program's execution
- The call was correct ↔ the device was actually controlled
- Fact score ↔ source score

When you write a difference, show both sides with class examples.

---

## Exam-day steps

1. Open the week 15 LMS assignment (it opens at the start time)
2. Read the two question numbers and open those questions in the bank
3. Write ①②③ with numbers in a text editor or VS Code
4. Paste into the input box and submit
5. Check your submission in the submission list

---

## Block 2 lab

- Pick three of Q08–Q13 and write ①②③ answers in a text editor
- Grade one of your Block 1 answers yourself with the 5·3·0 rubric
- Add a class example to every item that has no evidence

[Lab sheet](lab.md) · 10 min break after the 30 min lab.

---

<!-- _class: lead -->

# Block 3 · 30-minute exam
## Final exam

---

## Minute 0 · Start

- Open the LMS assignment
- Read the two question numbers
- Open a text editor

If the assignment is missing, refresh and then raise your hand.

---

## Minutes 0–27 · Writing

- Number each answer ①②③
- Give one class example as evidence per item
- If you do not know an item, write what you know and move on. Empty items get 0

---

## Minutes 27–30 · Submitting

- Paste your answers from the editor into the input box
- Submit and check the submission list
- After 30 minutes you can no longer submit

---

## When stuck

| Symptom | What to do |
|---|---|
| The assignment is missing | Refresh; if still missing, raise your hand |
| Logged out while submitting | Log in again, paste from the editor, raise your hand to have the time recorded |
| You do not know one item | Write what you know and move on |

Recorded technical problems are compensated.

---

## After the exam · Grading

- 5, 3, or 0 points per item, 15 per question, 30 in total
- Only answers in the input box are graded
- Model answers and grading points are not published

[Rubric](rubric.md)

---

## The chatbot assignment is separate

| Item | Points | Evaluation |
|---|---:|---|
| Project presentation | 10 | Chatbot AI Q&A, measured by the instructor after the deadline |
| Final assignment | 20 | Development report |
| Final exam | 30 | This exam (two essay questions) |

[Presentation rubric](presentation_rubric.md) · [Assignment rubric](assignment_rubric.md)

---

## Materials

- [Week 15 guide](README.md)
- [Essay question bank, 13 questions](question_bank.md)
- [Lab sheet](lab.md)
- [Rubric](rubric.md)

---

## Summary

- The exam is two of the 13 public questions, 30 minutes, 30 points
- Number each answer ①②③ and ground it in class examples
- Write in a text editor first, then paste into the LMS assignment
