# Evaluation evidence checklist

One page to check before the 15-minute session. The examiner gives full marks
only for evidence shown live, so every “Done” row below needs a link, a
screenshot or a command you can open.

## Team details (fill before the session)

| Field | Value |
| --- | --- |
| Group / team no. | Group 1 · Team __ |
| Project idea | Student Task Organizer |
| Date · hall / lab · start–end | to fill |
| Repository | <https://github.com/LolzInZaHolz/student-task-organizer> |
| Deployed app URL | <https://web-production-bb95bc5f.up.railway.app> |
| Jira board link | <https://n3ae.atlassian.net/jira/software/projects/STO/boards/1?filter=&groupBy=none> |
| Examiner | Dr Cherry Aly |

| # | Student ID | Name | Role | Present |
| --- | --- | --- | --- | --- |
| 1 | to fill | Abdullah Hesham | PO | yes |
| 2 | to fill | Nour | Dev | yes |
| 3 | to fill | Eyad | SM | yes |
| 4 | to fill | Ahmed Ramez | Dev | yes |
| 5 | to fill | Ahmed El Gendy | CI-CD | yes |

## Part A — team evaluation (10 marks)

### 1. MVP (3 marks) — all four epics live, key rule enforced, no crash

| Evidence | Where | Status |
| --- | --- | --- |
| Courses: add, list, colour, duplicate `409`, delete empty, `409` with tasks | `/` and `routers/courses.py` | Code done; live check done |
| Tasks: add assignment/exam, filter, sort, complete, delete | `/tasks` and `routers/tasks.py` | Code and live check done (sort in PR #31) |
| Week: Monday–Sunday, per-day and weekly effort, today highlight | `/week` and `routers/calendar.py` | Code and live check done (highlight in PR #30) |
| Warnings: exam clash, overload (>3 deadlines in 2 days), type filter | `/warnings` and `routers/warnings.py` | Code and live check done |
| Key rule enforced | `routers/warnings.py`, `test_warnings.py` | Done |
| No crash in the live demo | <https://web-production-bb95bc5f.up.railway.app> | Verified: all pages `200` |

**Demo:** add a course, add two tasks, open `/week`, open `/warnings`, show the
clash and overload. Keep the seeded data ready.

### 2. Agile process (2.5 marks) — Jira, sprints, metrics, DoD, rotation

| Evidence | Where | Status |
| --- | --- | --- |
| Jira backlog 15+ stories with GWT | Jira board; `docs/jira-export.csv` (live, all `Done`) | Done (PO) |
| 4 epics + 20 stories | Jira board (export shows 4 epics + 20 real stories) | Done (PO) |
| Sprint goals 1–4 | Jira + `docs/sprint-goals.md` | Done |
| Burndown / velocity | Jira reports + `docs/metrics/velocity.svg` | Charts exist; Jira reports to screenshot |
| Definition of Done, applied | `docs/definition-of-done.md` | Done |
| PO/SM rotated at Sprint 3 | `docs/team-playbook.md`, `docs/sprint-goals.md`, Sprint 3 commits, Jira | Done |
| Sprint 4 retro with action items | `docs/sprint-4-retro.md` | Done |
| Review log | `docs/review-log.md` (SM) | Done |

### 3. Engineering quality (2.5 marks) — CI, Gherkin, Docker, deployment, reviews, tag

| Evidence | Where | Status |
| --- | --- | --- |
| CI green: flake8 + tests | GitHub Actions `lint-and-test` | Done |
| Coverage 80%+ | 79 tests, 97.57% | Done |
| 5+ Gherkin scenarios | 10 scenarios in `features/` | Done |
| Docker build | CI step `Build Docker image` | Done |
| Container smoke test | CI step `Smoke-test the Docker image` | Done |
| Live deployment | <https://web-production-bb95bc5f.up.railway.app>, `/api/health` | Verified |
| PRs reviewed | `docs/review-log.md` — one third-party review on #21; author-written post-merge comments on #20 and #22–#29; #30–#33 have no review or comment, only green CI | Partial — be honest about #30–#33 |
| Branch protection | `main` and `dev` require `lint-and-test` | On; approvals optional |
| `v1.0` tag | GitHub tags / releases | Done |
| `v1.1` tag | `v1.1` (2026-12-07) + GitHub release | Done |
| Commits from all five members | `git log main --format="%an"` | Done - every member is attributed: Abdullah 29, Ahmed El Gendy 3, Ahmed Ramez 3, Nour 1, Eyad 1 on `main` (the Sprint 4 feature commits also keep the `Co-authored-by:` trailers) |

### 4. User feedback (1 mark) — 3+ real users, recorded, 2+ findings → Sprint 4

| Evidence | Where | Status |
| --- | --- | --- |
| 3 real users tested the MVP | `docs/user-feedback.md` | Done |
| Feedback recorded with quotes | `docs/user-feedback.md` | Done |
| 2+ findings turned into Sprint 4 stories | #13 sorting, #14 today, #15 filter, #12 delete | Done — all four merged |
| Delivered in Sprint 4 | PRs #20, #21, #30, #31 | Done |

### 5. Demo and teamwork (1 mark) — 10 minutes, every member speaks, coordinated Q&A

| Evidence | Where | Status |
| --- | --- | --- |
| 10-minute script with 5 speakers | `docs/demo-script.md` | Done |
| 5-minute Q&A preparation | `docs/viva-prep.md` | Done |
| Rehearsed twice with a timer | team | Pending |
| Fallback recording of the live app | team | Pending |

## Evidence shown live — bring these tabs

- [ ] README with the Railway URL, Jira link and CI badge.
- [ ] `git log` or the GitHub contributors page showing five authors.
- [ ] Latest green CI run, including the Docker build and container smoke test.
- [ ] Coverage report (97.57%).
- [ ] Jira board, backlog and the velocity/burndown report.
- [ ] `docs/definition-of-done.md` and `docs/sprint-4-retro.md`.
- [ ] `docs/user-feedback.md` and the Sprint 4 stories it produced.
- [ ] `docs/ai-log.md` with verification notes.
- [ ] `v1.0` (and `v1.1`) tag and the live Railway URL.
- [ ] `docs/review-log.md` and a PR with an approval/comment.

## Part B — individual discussion (5 marks each)

Each member gets one own-work question (1–3) and one concept question (4–11).
The prepared answers are in `docs/viva-prep.md`.

| Member | Own work | Concept questions to prepare |
| --- | --- | --- |
| 1 (PO) | 1.4 delete course (#12, PR #20) | 4 DoD, 5 velocity, 7 feedback, 10 deployment |
| 2 (Dev) | 3.4 today highlight (#14) | 8 CI, 9 Gherkin |
| 3 (SM) | 2.4 task sorting (#13) + process evidence | 5 velocity, 6 retro, 7 feedback |
| 4 (Dev) | 4.4 warning filter (#15, PR #21) + live verification | 4 DoD, 8 CI, 11 AI |
| 5 (CI-CD) | 5.4 smoke test (#16) | 8 CI, 10 deployment, 11 AI |

## Red flags to clear before you enter the room

- [x] **Five distinct commit authors.** All five accounts commit on `main`
      (29 / 3 / 3 / 1 / 1) and every author email resolves to that member's
      GitHub account, so the contributors graph shows all five.
- [x] **Live Railway URL** pasted into the README and the form.
- [x] **Jira board link** pasted into the README and the form.
- [x] **Reviews**: one real third-party review on #21; author-written post-merge
      comments on #20 and #22–#29; **no review on #30–#33**. The repo shows
      exactly this, so say it the same way — see `docs/review-log.md`.
- [x] **`v1.1` tag** — cut on 2026-12-07 with a GitHub release.
- [ ] **Seed data** added after the final redeploy.
- [ ] **Peer evaluation form** completed by all five.
- [ ] **Rehearsal** done twice with a timer; every member speaks.
