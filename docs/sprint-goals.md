# Sprint goals

The team runs four one-week sprints. Every sprint has one story per member,
so five stories are planned each sprint (twenty stories in total).

## Role rotation

The PO and SM roles rotate at Sprint 3 to satisfy the rubric:

| Member | Sprint 1–2 | Sprint 3–4 |
| ------ | ---------- | ---------- |
| 1 | Product Owner | Developer |
| 2 | Scrum Master | Developer |
| 3 | Developer | Product Owner |
| 4 | Developer | Scrum Master |
| 5 | CI-CD | CI-CD |

Member 3 owns the product vision and backlog from Sprint 3; Member 4 runs the
ceremonies and the retro. The story allocation below does not change — every
member still delivers one story per sprint.

## Sprint 1 — Walking skeleton

**Goal:** every one of the four MVP epics has a thin end-to-end slice that a
user can reach in the browser and that CI tests.

| Story | Owner | Role | Outcome |
| --- | --- | --- | --- |
| 1.1 Add and list courses | Member 1 | PO | `POST/GET /api/courses` and the course page |
| 2.1 Create and list tasks | Member 2 | SM | `POST/GET /api/tasks` and the task page |
| 3.1 Week view API | Member 3 | Dev | `GET /api/calendar/week` groups tasks by day |
| 4.1 Exam clash warning | Member 4 | Dev | `GET /api/warnings` flags two exams on one day |
| 5.1 CI pipeline and branch protection | Member 5 | CI-CD | `lint-and-test` runs on every pull request |

## Sprint 2 — Harden and test

**Goal:** the skeleton survives bad input, every endpoint has tests, and the
coverage and Gherkin gates are enforced by CI.

| Story | Owner | Outcome |
| --- | --- | --- |
| 1.2 Course validation and duplicate handling | Member 1 | trimmed names, `409` on duplicates, colour format check |
| 2.2 Edit, complete and delete tasks | Member 2 | `PATCH` and `DELETE /api/tasks/{id}` |
| 3.2 Weekly effort totals | Member 3 | per-day and per-week effort hours |
| 4.2 Overload warning rule | Member 4 | more than three deadlines in two days |
| 5.2 Coverage gate and Gherkin suite | Member 5 | `--cov-fail-under=80` and five passing scenarios |

## Sprint 3 — Workload intelligence and UX

**Goal:** the app is pleasant to use, every page talks to the live API, and it
runs at a public URL.

| Story | Owner | Outcome |
| --- | --- | --- |
| 1.3 Course colour and detail endpoint | Member 1 | `GET /api/courses/{id}`, colour shown in lists |
| 2.3 Task filters | Member 2 | filter by course, type and completion |
| 3.3 Week page | Member 3 | seven-day grid with previous/next week |
| 4.3 Warnings page | Member 4 | clash and overload badges with affected tasks |
| 5.3 Public deployment and health check | Member 5 | Render deployment, `/api/health` |

## Sprint 4 — Release v1.0

**Goal:** tag `v1.0` on a deployed, green build; finish the process artefacts
and rehearse the ten-minute demo with every member speaking.

| Story | Owner | Outcome |
| --- | --- | --- |
| 1.4 Delete a course safely | Member 1 | `DELETE /api/courses/{id}` rejects courses that still have tasks |
| 2.4 Task sorting and empty states | Member 2 | `?sort=due_date`, clear empty states |
| 3.4 Today highlight and boundary tests | Member 3 | current day highlighted, week boundary tests |
| 4.4 Warning type filter | Member 4 | `?type=exam_clash` / `?type=overload` |
| 5.4 v1.0 release and demo rehearsal | Member 5 | tag, release notes, timed demo, retro |
