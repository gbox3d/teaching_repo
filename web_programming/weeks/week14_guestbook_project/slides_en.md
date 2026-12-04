---
marp: true
theme: default
paginate: true
header: "Web programming · Week 14"
footer: "Second project · Plan presentation"
---

# Guestbook Site Project Guidelines and Plan Presentation

| Day | Explanation and demo 30 min | Lab 60 min |
|---|---|---|
| Day 1 | Project scope, required features, demo scenes, buttons and requests, screenshots, README report | Check the required features, fix them, draft the plan |
| Day 2 | Plan and presentation, grading, final submission, Week 15 problem bank | Plan presentations and feedback |

No new features this week. In a new repository, `web-week14`, finish a site built from the Week 13 final version with your own home and about pages.

[Project brief](project_brief.md) · [Rubric](rubric.md)

---

## Day 1 · 0–5 min · The project at a glance

| When | Submission or presentation | Points |
|---|---|---|
| Week 14, Day 2 | One-page plan and a demo of the current site | 5 |
| Week 15, Day 2 | Repository, public URL, README version 2 and a demo video | 15 |

The project is a three-page site: home, about and guestbook. Start from the Week 13 [complete guestbook](../week13_guestbook_crud/examples/day2/web-week13/README.md) and replace the home and about content with your own from Weeks 9–10. This is an individual project; deadlines and presentation order follow the class notice. Scores are separate from the Week 9 first project and the Week 15 final exam.

---

## Day 1 · 5–10 min · Six required features

| Feature | What to show |
|---|---|
| Three pages and menu | Move between pages; the menu folds at 375 px; home and about show your own content |
| Home buttons | Change greeting, dark mode, click count |
| Save an entry | A new entry ID after **저장** (Save) |
| List and reload | **목록 보기** (View list); the same entry after a reload |
| Edit an entry | New text under the same ID |
| Delete and read again | Only that row disappears; GET for the same ID returns `[]` |

---

## Day 1 · 10–15 min · Choose the demo scenes

Choose one scene that follows a single entry to the end and one home scene.

1. On the Pages URL, move between the three pages and press the home buttons.
2. On localhost, save one entry and read its ID.
3. Find that ID with **목록 보기**, reload, and find it again.
4. Edit the same entry, delete it, then read the same ID again.

The guestbook reads `config.json`, which is excluded from Git, so demonstrate it on localhost.

---

## Day 1 · 15–19 min · Buttons and requests

| Button | HTTP request | Response to check |
|---|---|---|
| **저장** (Save) | POST | `201`, a new entry ID |
| **목록 보기** (View list) | GET | `200`, the entries for your tag |
| **수정** (Update) | PATCH | `200`, one updated row (`[]` means nothing was updated) |
| **삭제** (Delete) | DELETE | `204`, no body → GET for the same ID returns `200 []` |

Write this table in your plan with the button names from your own site.

---

## Day 1 · 19–23 min · Three screenshots

| Screenshot | Screen |
|---|---|
| 1 | Home with dark mode on and a higher click count (public URL visible) |
| 2 | A saved guestbook entry and its ID (localhost) |
| 3 | The list after an edit, or `[]` when the same ID is read after a delete |

Keep the publishable key, other students' entries and real names out of the screenshots. In Network, capture the Response tab; the Headers tab shows the key.

---

## Day 1 · 23–27 min · README report

The report is version 2 of the repository's `README.md`. Start from the Week 9 version 1 and use the headings below.

```text
# Site name
## Public URL       Pages URL (the guestbook runs on localhost)
## How to run       Static server command, config.json setup (do not write the key)
## Features         Six required features and three screenshots in screenshots/
## Code             One block that sends a request, one block that updates the screen
## Problems solved  Three lines: problems you fixed or known limitations
```

---

## Day 1 · 27–30 min · 60-minute lab

| Lab time | Task |
|---|---|
| 0–10 min | Static server, open the three pages and the guestbook, check `config.json` |
| 10–25 min | Check the six required features |
| 25–40 min | Fix what does not work by comparing it with that week's example |
| 40–50 min | Demo scenes and the button–request table |
| 50–60 min | Draft screenshots and a draft one-page plan |

[Lab page](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_guestbook_project) · [Lab sheet](lab.md) · [Walkthrough](walkthrough.md)

---

## Day 2 · 0–5 min · The one-page plan

- One sentence about the site, and the page structure (site map)
- Which of the six required features work and which do not
- Demo scenes and the button–request table
- Schedule until the Week 15 final submission
- Environment: static server command, whether `config.json` is ready (do not write the key), Pages URL

---

## Day 2 · 5–10 min · Three-minute presentation

| Time | Task |
|---|---|
| First minute | Pages: three pages and home buttons; localhost: save an entry and show the list |
| Second minute | Features that do not work yet and the remaining schedule |
| Next 30 seconds | Answer a question and point to one request line (the `method` in `fetch`) |
| Last 30 seconds | Switch the screen to the next presenter |

No presentation slides are needed. Open only the one-page plan and the running site.

---

## Day 2 · 10–15 min · Grading

| Stage | Points | What is checked |
|---|---|---|
| Plan presentation | 5 | Site and pages 1, checks and remaining work 1, buttons and requests 1, schedule and environment 0.5, current demo 0.5, code explanation 1 |
| Final demo (video) | 9 | The six required features, 1.5 each |
| README report | 6 | How to run, features and screenshots, code, problems solved, 1.5 each |

Edit and delete that do not work yet cost no plan points. A guestbook that does not run on the Pages URL is not penalized either. A video outside 2–3 minutes loses 1 point; no video scores 0 for the final demo. Showing the three pages, menu and home buttons only on localhost, or a Pages URL that does not open, loses 0.5 points.

---

## Day 2 · 15–20 min · Final submission

| Item | Contents |
|---|---|
| Repository `web-week14` | HTML and JS for three pages, `config.example.json`, `load-config.js`, `images/`, `screenshots/`, `.gitignore` (excludes `config.json` and `.env`) |
| Public URL | `https://<id>.github.io/web-week14/` |
| `README.md` version 2 | Public URL, how to run, features with three screenshots, code, problems solved |
| Demo video | 2–3 min: three pages, menu and home buttons on Pages; the four guestbook features on localhost. Not in the repository |

Keep `config.json`, `.env` and the publishable key out of the repository and the video. The deadline is Week 15, Day 2.

---

## Day 2 · 20–25 min · Week 15 problem bank released

The [Week 15 problem bank](../week15_final_exam/examples/README.md) is released today. Practice with the same items on Week 15 Day 1. The Day 2 final exam uses bank items with different values.

`w14_rest_edit` asks for the `fetch` code of one PATCH or DELETE request on one guestbook entry. It covers the requests from Week 13 Day 2.

[Final exam practice](lab.md#기말-대비-연습)

---

## Day 2 · 25–30 min · Order and feedback

Three minutes each, including a 30-second screen switch: 20 students in 60 minutes. Larger classes follow the order and length in the class notice.

Listeners write one strength and one thing to fix for each talk. Each presenter adds one piece of feedback to the plan.

[Lab page](https://github.com/gbox3d/teaching_repo/tree/main/web_programming/weeks/week14_guestbook_project) · [Lab sheet](lab.md)

---

# Next class · Final exam and project submission

- Week 15, Day 1: practice with the problem bank
- Week 15, Day 2: individual final exam and final submission of the second project (repository, public URL, README version 2, demo video)

Fix the features marked as not working in your plan first, then take the three screenshots again.
