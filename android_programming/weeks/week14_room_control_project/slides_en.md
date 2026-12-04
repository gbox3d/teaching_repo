---
marp: true
theme: default
paginate: true
header: Android Programming · 14
footer: RoomControl · LAN
---

# Room Control Project Guidelines and Plan Presentation

Week 14

Day 1: project guidelines and required-feature check

Day 2: plan presentations and the Week 15 problem bank release

Finish the Week 11–13 app as a project and add one scene button of your own.

---

# Day 1 · 0–5 min · Project at a glance

| Item | Detail |
|---|---|
| Build | Standalone app `RoomControl` (room control) |
| Submit | Source project, three screenshots, run report, demo video |
| Plan | Presented on Week 14 Day 2, 10 points |
| Final submission | Week 15 Day 2, 20 points |

The Week 15 exam and the project are scored separately.

---

# Day 1 · 5–10 min · Six required features

| Feature | Week built | Check |
|---|---|---|
| Connect, leave, control again | 11, 13 | Restart from the connection screen |
| Lamp selection, on, off | 11–12 | Only the selected LED changes |
| Brightness and completion | 12 | Completion text after the reply |
| Room temperature and humidity | 13 Day 1 | Same values as WlEno |
| Call display | 13 Day 2 | Two presses, two lines |
| My scene button | 14 | Two or more commands in one press |

---

# Day 1 · 10–15 min · Choose room scenes

| Scene | Actions | Check in WlEno |
|---|---|---|
| Study setup | Desk at maximum, bedside off | LED 0 bright, LED 1 off |
| Bedtime setup | Desk off, bedside dim | LED 0 off, LED 1 dim |
| Leaving | All room lights off | Every LED off |
| Room status | Read climate, press input | Same values, two call lines |

Each scene becomes one line of the demo order. Turn one of them into your scene button.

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
| [Start study] scene button (example) | pwm 0 255 → off 1 |

The scene button calls `send` in order inside its listener. Rewrite the table with your own button labels.

---

# Day 1 · 19–23 min · Three screenshots and a demo video

1. Control screen and the lamp result
2. Same temperature and humidity in WlEno and the app
3. Call history after the WlEno input button

Capture the app and the WlEno window together in one image.

Record a 2–3 minute demo video with both windows in view. The final demo is scored from the video: -1 outside 2–3 minutes, 0 with no video, -2 if the source is missing or does not build.

Keep names, student IDs, and other personal data off the screen.

---

# Day 1 · 23–27 min · Run report

```text
1. Environment: emulator or phone, WlEno start command
2. Address: 10.0.2.2:8266 for an emulator on the same PC
3. Demo order: connect → desk on → bedside on → desk off → brightness → climate
   → input → scene button → back → reconnect
4. Changed files and code explanation (including the scene button)
5. Problems solved or known limits
```

Two to three pages. Another person should be able to run the app from it.

---

# Day 1 · 27–30 min · 60-minute lab

- Fill in the required-feature checklist
- Fix a failing feature by comparing it with that week's example
- Choose your room scenes and the command order of your scene button
- Draft the one-page plan

Tomorrow, demonstrate what works now as it is.

---

# Day 2 · 0–5 min · One-page plan

- One-sentence app summary and the two screens
- Checklist result: what works and what does not
- Room scenes, and the name and commands of your scene button
- Button-to-command table
- Remaining work and order until Week 15
- Run environment and connection address

A separate slide presentation is unnecessary.

---

# Day 2 · 5–10 min · Three-minute talk

First minute: connect and show lamps, climate, and calls.

Second minute: explain what does not work yet, the scene button you will build, and the remaining work.

Next 30 seconds: point to one code location, explain it, and answer questions.

Last 30 seconds: switch screens for the next speaker. Three minutes each; twenty students take 60 minutes.

---

# Day 2 · 10–15 min · Project scoring

| Part | Points |
|---|---|
| Plan and current app talk | 10 |
| Final demo (demo video) | 12 |
| Run report | 8 |

The plan-talk demo checks only connection and lamp control (1.5 points). Climate, calls, and the scene button are scored in the final demo.

No physical board, UDP discovery, or contacts requirement.

---

# Day 2 · 15–20 min · Final submission

| Include | Leave out |
|---|---|
| Gradle settings, `app/src` | `build` folders |
| `app/libs/wleno-android-0.1.0.aar` | `local.properties` |
| Three screenshots, run report | Accounts, passwords, real contacts |
| 2–3 minute demo video | Screens that show names or student IDs |

Submit on Week 15 Day 2. The source alone must rebuild the app.

---

# Day 2 · 20–25 min · Week 15 problem bank released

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

Week 15 Day 2: final exam and final project submission (with the demo video)

See the [project brief](project_brief.md) · [rubric](rubric.md)
