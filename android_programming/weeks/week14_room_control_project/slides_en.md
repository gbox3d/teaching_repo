---
marp: true
theme: default
paginate: true
header: Android Programming · 14
footer: RoomControl · LAN
---

# Building the room-control project and presenting a plan

Week 14

Day 1: project guide and required-function check

Day 2: plan presentations and the Week 15 problem bank

No new features this week. Finish the Week 11–13 app as a project.

---

# Day 1 · 0–5 min · Project at a glance

| Item | Detail |
|---|---|
| Build | Standalone app `RoomControl` (room control) |
| Submit | Source project, three captures, run report |
| Plan | Presented on Week 14 Day 2, 10 points |
| Final submission | Week 15, 20 points |

The Week 15 exam and the project are scored separately.

---

# Day 1 · 5–10 min · Six required functions

| Function | Week learned | Check |
|---|---|---|
| Control screen after connecting | 11 | Control screen opens |
| Lamp selection, on, off | 11–12 | Only the selected LED changes |
| Brightness and completion | 12 | Completion text after the reply |
| Room temperature and humidity | 13 Day 1 | Same values as WlEno |
| Call display | 13 Day 2 | Two presses, two lines |
| Leave and control again | 11, 13 | Restart from the connection screen |

---

# Day 1 · 10–15 min · Choose room scenes

| Scene | Actions | Check in WlEno |
|---|---|---|
| Study setup | Desk at maximum, bedside off | LED 0 bright, LED 1 off |
| Bedtime setup | Desk off, bedside dim | LED 0 off, LED 1 dim |
| Leaving | All room lights off | Every LED off |
| Room status | Read climate, press input | Same values, two call lines |

Each scene becomes one line of the demo order.

---

# Day 1 · 15–19 min · Button-to-command table

| UI | Command or input |
|---|---|
| Desk on | on 0 |
| Bedside off | off 1 |
| Desk medium brightness | pwm 0 128 |
| All room lights off | off -1 |
| Read room conditions | dht11 |
| Show a call | Simulator input button |

Rewrite the table with your own button labels.

---

# Day 1 · 19–23 min · Three captures

1. Control screen and the lamp result
2. Same temperature and humidity in WlEno and the app
3. Call history after the WlEno input button

Capture the app and the WlEno window together in one image.

Keep names, student IDs, and other personal data off the screen.

---

# Day 1 · 23–27 min · Run report

```text
1. Environment: emulator or phone, WlEno start command
2. Address: 10.0.2.2:8266 for an emulator on the same PC
3. Demo order: connect → lamp → brightness → climate → input button → connection screen
4. Changed files and code explanation
5. Problems solved or known limits
```

Two to three pages. Another person should be able to run the app from it.

---

# Day 1 · 27–30 min · 60-minute lab

- Fill in the required-function checklist
- Fix a failing function by comparing it with that week's example
- Write your room scenes and button table
- Draft the one-page plan

Tomorrow, demonstrate what works now as it is.

---

# Day 2 · 0–5 min · One-page plan

- One-sentence app summary and the two screens
- Checklist result: what works and what does not
- Room scenes and button-to-command table
- Remaining work and order until Week 15
- Run environment and connection address

A separate slide presentation is unnecessary.

---

# Day 2 · 5–10 min · Three-minute talk

First minute: connect and show lamps, climate, and calls.

Second minute: explain what does not work yet and the remaining work.

Final minute: point to one code location, explain it, and answer questions.

Twenty students fit in 60 minutes. Follow the class schedule.

---

# Day 2 · 10–15 min · Project scoring

| Part | Points |
|---|---|
| Plan and current app talk | 10 |
| Final functional demo | 12 |
| Run report | 8 |

The plan talk does not lose points for functions that do not work yet.

No physical board, UDP discovery, or contacts requirement.

---

# Day 2 · 15–20 min · Final submission

| Include | Leave out |
|---|---|
| Gradle settings, `app/src` | `build` folders |
| `app/libs/wleno-android-0.1.0.aar` | `local.properties` |
| Three captures, run report | Accounts, passwords, real contacts |

The source alone must rebuild the app.

---

# Day 2 · 20–25 min · The Week 15 problem bank

Five problems come from the Week 11–13 labs.

Connection state and buttons, lamp on/off, brightness and all off, room climate, call history.

The exam uses the same problems with changed values.

See the Week 15 [problem bank](../week15_final_exam/examples/README.md).

---

# Day 2 · 25–30 min · Talk order and feedback

Check the talk order and keep the app running.

After the talk, add one piece of feedback to your plan.

Submit the plan as the class announcement says.

---

# Next class · Final exam and project submission

Week 15 Day 1: problem-bank practice

Week 15 Day 2: final exam and final project submission

See the [project brief](project_brief.md) · [rubric](rubric.md)
