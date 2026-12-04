---
marp: true
theme: default
paginate: true
header: Android Programming · 15
footer: RoomControl · LAN/TCP
---

# RoomControl final exam

Week 15 · RoomControl

Day 1: problem bank practice

Day 2: final hands-on exam and final project submission

No new features this week.

---

# Day 1 · 0–5 min: Problem bank and exam

Five problems cover the Week 11–13 control screen.

It is the same bank released on Week 14 Day 2.

Exam: 2–4 bank problems with changed values, 20 points

Exam answers are not published. A problem is done when every check passes.

---

# Day 1 · 5–10 min: Reading one problem

| Part | How to read it |
|---|---|
| Tasks | Which TODO to fill and which command to send |
| Checks | Results to match in the app and WlEno |
| Hints | Help when stuck, and answers to the explanation questions |
| Values of this problem | Text, ids, and numbers that change in the exam |
| Explanation questions | 1–2 sentences in the exam |

Example: [b02_lamp_buttons](examples/b02_lamp_buttons/README.md)

---

# Day 1 · 10–15 min: Starter code and TODOs

Copy `examples/starter` into a practice copy of RoomControl. Keep the original project for the project submission.

| TODO | Problem |
|---|---|
| 1 | b01 Connection state and control buttons |
| 2a–2c | b02 Turn the selected lamp on and off |
| 3a·3b | b03 Apply brightness and turn all lamps off |
| 4a·4b | b04 Room temperature and humidity |
| 5 | b05 Call history |

Every TODO is in `ControlActivity.kt`.

---

# Day 1 · 15–20 min: Start with TODO 1

```kotlin
client.connectionState.collect { state ->
    // TODO 1: show the state and enable the five control buttons only when ready.
}
```

The control buttons start disabled in the XML.

Fill TODO 1 before you can press the other buttons.

Do not edit the connection screen or the communication code.

---

# Day 1 · 20–25 min: How to check

Save → run → connect → checks → screenshot

Capture the app and the WlEno window together.

Example: `보냄: on 1` with LED 1 turned on

Cover the hints and answer each explanation question in one sentence.

---

# Day 1 · 25–30 min: Rubric

| What we check | Share |
|---|---|
| Behavior (checks) | about 60% |
| Code | about 20% |
| Explanation | about 20% |

One cause is deducted only once.

If a line does not build, comment it out with `//` and capture the running state.

---

# 60-minute problem bank practice

0–10 min: starter code, WlEno, connection

10–18 min b01 · 18–28 min b02 · 28–36 min b03

36–48 min b04 · 48–60 min b05

Finish the remaining problems before Day 2.

---

# Day 2 · 0–10 min: Questions and environment check

Ask about problems that blocked you in practice.

Start WlEno. An emulator on the same PC uses `10.0.2.2:8266`.

Connect with your own RoomControl.

If it does not connect, raise your hand. The proctor records the problem.

---

# Day 2 · 10–20 min: Exam rules

You receive the exam starter code. Only the selected TODOs are empty.

Read the problems and mark the values that differ from the bank.

If a value is in the XML, edit the XML first.

Open book: materials, search and AI tools are allowed. Time follows the announcement. No implementation hints are given.

---

# Day 2 · 20–30 min: Answers and submission

Three items per problem:

1. Your `ControlActivity.kt` (and the XML if you changed it)
2. A screenshot showing the app and the WlEno window together
3. A 1–2 sentence answer to the explanation question

Save and run once more right before submitting.

---

# Final project submission

The exam and the project are graded separately.

Project: source, three feature screenshots, run report, demo video (2–3 minutes)

Requirements: [Week 14 project brief](../week14_room_control_project/project_brief.md)

The final demo is scored from the video. The deadline and submission location follow the announcement.
