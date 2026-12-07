---
marp: true
theme: default
paginate: true
header: Android Programming · 15
footer: Essay final exam
---

# Essay final exam

Week 15 · Question banks W and J

Day 1: question bank review

Day 2: final exam and final project submission

No new features this week.

---

# Day 1 · 0–5 min: two question banks

| Type | Range | Questions |
|---|---|---|
| W | Weeks 1–7 and the LinearLayout UI workshop | W01–W13 |
| J | Weeks 1–13 | J01–J15 |

The class notice says which type you take.

[Bank W (Korean)](question_bank_W.md) · [Bank W (English)](question_bank_W_en.md) · [Bank J (Korean)](question_bank_J.md)

---

# Day 1 · 5–10 min: how the exam works

| Item | Rule |
|---|---|
| Questions | Taken from your question bank |
| Numbers | Announced when the exam starts |
| Points | 5 per item, 15 per question |
| Count, time, submission | As announced |

There is no hands-on part. You submit written answers.

---

# Day 1 · 10–15 min: reading a question

Every question has the same shape.

1. What to explain: "Explain Fragment and build an example to explain it"
2. ① ②: the concept. What it is and why
3. ③: an example. Code and what each line does

① ② ③ are scored separately. Number them in your answer.

---

# Day 1 · 15–20 min: answer shape (not in the bank)

"Explain Toast" ② the three arguments of `makeText` and `show()`

```kotlin
Toast.makeText(this, "Hi, $name", Toast.LENGTH_SHORT)  // screen, text, duration
    .show()                                           // needed to appear
```

Claim → reason → point to the line in the example

Remove `.show()` and nothing appears. Running it checks your explanation.

---

# Day 1 · 20–25 min: scoring

| Points | Standard |
|---:|---|
| 5 | Correct, and explains why. In ③ the example shows the explanation |
| 3 | Partly right, or terms only. In ③ code with no explanation |
| 0 | Wrong, a different item, or empty |

Small syntax slips are not penalized. Model answers and scoring points stay private.

---

# Day 1 · 25–30 min: exam rules

Open book. Use the course materials, your own projects, web search, and AI tools.

Not allowed: talking with others, sharing screens or files

You may use AI, but write the answer in your own words.

Questions are answered only about wording and submission problems.

---

# Question bank review · 60 min

0–5 min check your type, open the bank and a text editor

5–25 min ① ② of one question

25–40 min write and run the ③ example

40–45 min score yourself with 5·3·0

45–60 min a second question

---

# Day 2 · 0–10 min: questions and submission check

Ask about the questions and weeks you got stuck on.

Open the announced submission box.

If it does not open, raise your hand. The proctor records the problem.

---

# Day 2 · 10–20 min: exam-day steps

1. Check the announced numbers and open them in your bank
2. Write the number (e.g. W05) and ① ② ③ in a text editor
3. If you miss an item, write what you know and move on
4. Five minutes before the end, paste and submit
5. Check your answer in the submission list

---

# Day 2 · 20–30 min: if you get stuck

| Problem | What to do |
|---|---|
| No submission box | Refresh, then raise your hand |
| Logged out | Log in again and paste from your text editor |
| You cannot answer an item | Write what you know and move on. Blank is 0 |

The proctor records outages and extends your time.

---

# Final project submission

Classes that did the Week 14 project submit it this week.

The final exam and the project are scored separately.

Project: source, 3 feature captures, run report, demo video (2–3 min)

Rules: [Week 14 project brief](../week14_room_control_project/project_brief.md)

The final demo score comes from the demo video. Follow the class notice for the deadline and where to submit.
