# Sprint goals

The team runs four one-week sprints. Every sprint has one story per member,
so five stories are planned each sprint (twenty stories in total).

## Role rotation

The PO and SM roles rotate at Sprint 3 to satisfy the rubric:

| Member | Sprint 1–2 | Sprint 3–4 |
| ------ | ---------- | ---------- |
| 1 | Scrum Master | **Product Owner** |
| 2 | Developer | Developer |
| 3 | **Product Owner** | **Scrum Master** |
| 4 | Developer | Developer |
| 5 | CI-CD | CI-CD |

Member 1 and Member 3 swapped the PO and SM roles at Sprint 3. Member 1 owns
the product vision, backlog and Jira board from Sprint 3; Member 3 runs the
ceremonies, reviews and the Sprint 4 retro. The story allocation below does not
change — every member still delivers one story per sprint.

## Sprint 1 — Walking skeleton

**Goal:** every one of the four MVP epics has a thin end-to-end slice that a
user can reach in the browser and that CI tests.

| Story | Owner | Role | Outcome |
| --- | --- | --- | --- |
| 1.1 Add and list courses | Member 1 | SM | `POST/GET /api/courses` and the course page |
| 2.1 Create and list tasks | Member 2 | Dev | `POST/GET /api/tasks` and the task page |
| 3.1 Week view API | Member 3 | PO | `GET /api/calendar/week` groups tasks by day |
| 4.1 Exam clash warning | Member 4 | Dev | `GET /api/warnings` flags two exams on one day |
| 5.1 CI pipeline and branch protection | Member 5 | CI-CD | `lint-and-test` runs on every pull request |

## Sprint 2 — Harden and test

**Goal:** the skeleton survives bad input, every endpoint has tests, and the
coverage and Gherkin gates are enforced by CI.

| Story | Owner | Role | Outcome |
| --- | --- | --- | --- |
| 1.2 Course validation and duplicate handling | Member 1 | SM | trimmed names, `409` on duplicates, colour format check |
| 2.2 Edit, complete and delete tasks | Member 2 | Dev | `PATCH` and `DELETE /api/tasks/{id}` |
| 3.2 Weekly effort totals | Member 3 | PO | per-day and per-week effort hours |
| 4.2 Overload warning rule | Member 4 | Dev | more than three deadlines in two days |
| 5.2 Coverage gate and Gherkin suite | Member 5 | CI-CD | `--cov-fail-under=80` and ten passing scenarios |

## Sprint 3 — Workload intelligence and UX

**Goal:** the app is pleasant to use, every page talks to the live API, and the
deployment path and health check are in place.

| Story | Owner | Role | Outcome |
| --- | --- | --- | --- |
| 1.3 Course colour and detail endpoint | Member 1 | PO | `GET /api/courses/{id}`, colour shown in lists |
| 2.3 Task filters | Member 2 | Dev | filter by course, type and completion |
| 3.3 Week page | Member 3 | SM | seven-day grid with previous/next week |
| 4.3 Warnings page | Member 4 | Dev | clash and overload badges with affected tasks |
| 5.3 Public deployment and health check | Member 5 | CI-CD | Docker build, Railway deployment, `/api/health` |

Sprint 3 is also the rotation point: Member 1 moved from SM to PO and Member 3
from PO to SM. The change is visible in the Sprint 3 commit history and in the
Jira board.

## Sprint 4 — Release v1.0 and v1.1

**Goal:** tag `v1.0` on a green build, finish the Sprint 4 stories, deploy the
Docker image on Railway, tag `v1.1`, and rehearse the 15-minute evaluation
(10-minute demo + 5-minute Q&A) with every member speaking.

| Story | Owner | Role | Outcome |
| --- | --- | --- | --- |
| 1.4 Delete a course safely | Member 1 | PO | `DELETE /api/courses/{id}` rejects courses that still have tasks |
| 2.4 Task sorting | Member 3 | SM | `?sort=due_date`, `?sort=effort`, `?sort=title` |
| 3.4 Today highlight and boundary tests | Member 2 | Dev | current day highlighted, week boundary tests |
| 4.4 Warning type filter | Member 4 | Dev | `?type=exam_clash` / `?type=overload` |
| 5.4 Release and deployment smoke test | Member 5 | CI-CD | `scripts/smoke_test.py`, Railway URL, `v1.1` notes |

Nour and Eyad swapped the 2.4/3.4 delivery during Sprint 4: Nour had already
built the week-view highlight, so he keeps 3.4 and Eyad takes 2.4 with the SM
process evidence. Each member still delivers one Sprint 4 story.

### Sprint 4 metrics

| Sprint | Committed | Completed |
| --- | --- | --- |
| Sprint 1 | 14 | 14 |
| Sprint 2 | 21 | 21 |
| Sprint 3 | 14 | 14 |
| Sprint 4 | 12 | update after the remaining PRs merge |

The velocity and burndown charts are in [`metrics/`](metrics/). The Jira reports
are the live source for the demo.
