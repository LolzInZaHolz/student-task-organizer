# Student Task Organizer

A student planner built as a course project: register your courses, add
assignments and exams with due dates and estimated effort, see the week ahead,
and get warned when your workload is unrealistic.

All four MVP epics work end to end in the browser and against the API. The app
is designed for a public deployment (see [Deployment](#deployment)) and is
released as **v1.0**.

**Deployed app:** _add the public Render URL here._
**Jira board:** _add your Jira board URL here._

## What works today

- **Courses:** add, list and fetch a course, with an optional `#RRGGBB` colour.
- **Tasks:** create, list, filter, edit, complete and delete assignments/exams.
- **Week view:** a Monday-to-Sunday grid with per-day and weekly effort totals.
- **Warnings:** exam clashes and deadline overloads, excluding completed work.
- **Pages:** `/` courses, `/tasks`, `/week`, `/warnings`, all talking to the API.
- **Quality gates:** flake8, 60 tests, 10 Gherkin scenarios and 80%+ coverage in CI.

## Quick start

Requires Python 3.14 (the same version CI uses).

```powershell
py -3.14 -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload
```

- Web UI: <http://127.0.0.1:8000>
- Interactive API docs: <http://127.0.0.1:8000/docs>
- Health check: <http://127.0.0.1:8000/api/health>

## Tests, coverage and lint

```powershell
pytest -q        # runs unit tests + Gherkin and enforces 80% coverage
flake8 .         # style gate
```

`pytest.ini` adds `--cov-fail-under=80`; `.coveragerc` measures application
code only (tests, virtual environments and lab folders are omitted). The
Gherkin features live in `features/` and are wired up by `test_bdd.py`.

## Docker

```powershell
docker build -t student-task-organizer .
docker run --rm -p 8000:8000 -e PORT=8000 student-task-organizer
```

CI builds the image and smoke-tests `/api/health` inside the container.

## API

| Method | Path                      | Purpose                       | Responses             |
| ------ | ------------------------- | ----------------------------- | --------------------- |
| GET    | `/api/health`             | Deployment health check       | 200                   |
| POST   | `/api/courses`            | Register a course             | 201 · 400 · 409 · 422 |
| GET    | `/api/courses`            | List courses                  | 200                   |
| GET    | `/api/courses/{id}`       | Fetch one course              | 200 · 404             |
| POST   | `/api/tasks`              | Create a task                 | 201 · 404 · 422       |
| GET    | `/api/tasks`              | List/filter tasks             | 200                   |
| GET    | `/api/tasks/{id}`         | Fetch one task                | 200 · 404             |
| PATCH  | `/api/tasks/{id}`         | Edit or complete a task       | 200 · 404 · 422       |
| DELETE | `/api/tasks/{id}`         | Delete a task                 | 204 · 404             |
| GET    | `/api/calendar/week`      | Week view (`?start=YYYY-MM-DD`) | 200 · 422           |
| GET    | `/api/warnings`           | Exam clashes and overloads    | 200                   |

Task filters: `?course_id=`, `?type=assignment|exam`, `?completed=true|false`.

### Course contract

```json
{
  "id": 1,
  "name": "Software Engineering",
  "code": "CS301",
  "color": "#2563EB"
}
```

- `name` is required, trimmed, and unique (case-insensitive); duplicates return `409`.
- `code` is optional; blank strings are stored as `null`.
- `color` is optional and must be a six-digit hex value such as `#2563EB`.
- `id` is generated from the highest existing id, so ids are never reused.

### Task contract

```json
{
  "id": 1,
  "course_id": 1,
  "title": "Database coursework",
  "type": "assignment",
  "due_date": "2026-11-20",
  "effort_hours": 4.0,
  "completed": false
}
```

`type` is `"assignment"` or `"exam"`; `due_date` is ISO `YYYY-MM-DD`;
`effort_hours` must be greater than 0 and at most 100.

## Project structure

```text
.
├── .github/workflows/ci.yml   # lint, Gherkin count and coverage on every PR
├── .coveragerc                # coverage scope and 80% gate
├── .flake8                    # linter configuration
├── main.py                    # app setup, router wiring, page routes
├── models.py                  # Pydantic models shared by every feature
├── store.py                   # in-memory lists (the seam for a database)
├── conftest.py                # shared pytest fixtures
├── routers/
│   ├── courses.py             # EPIC-01 - Member 1
│   ├── tasks.py               # EPIC-02 - Members 2 and 5
│   ├── calendar.py            # EPIC-03 - Member 3
│   └── warnings.py            # EPIC-04 - Member 4
├── features/                  # Gherkin scenarios (pytest-bdd)
├── test_bdd.py                # step definitions for the features
├── test_courses.py            # course tests
├── test_tasks.py              # task tests
├── test_calendar.py           # week view tests
├── test_warnings.py           # warning rule tests
├── test_pages.py              # page and health smoke tests
├── static/                    # shared CSS and one page per epic
├── docs/                      # process artefacts (see below)
├── render.yaml                # Render deployment blueprint
├── Procfile                   # generic process definition
└── requirements.txt           # pinned dependencies (CI uses the same file)
```

## Branching and CI

| Branch            | Purpose                                            |
| ----------------- | -------------------------------------------------- |
| `main`            | Always demoable; merged from `dev` at a release    |
| `dev`             | Integration branch; all feature PRs land here      |
| `feature/<story>` | One story per branch, deleted after merge          |

1. Branch from `dev`.
2. Commit in small steps.
3. Push and open a pull request into `dev`.
4. GitHub Actions runs flake8, the Gherkin count and `pytest` with coverage;
   the `lint-and-test` check must be green.
5. One teammate reviews, then the PR is squash-merged.
6. At the end of the sprint, `dev` is merged into `main`.

Branch protection on `main` and `dev` requires the `lint-and-test` check, so a
red build cannot be merged. The per-member runbook is in
[`docs/team-playbook.md`](docs/team-playbook.md).

## Team and sprint allocation

Five members, one story per member per sprint, four sprints (twenty stories).

| Member | Role | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 |
| ------ | ---- | -------- | -------- | -------- | -------- |
| 1 | Product Owner | 1.1 Courses | 1.2 Validation | 1.3 Colour/detail | 1.4 Delete course |
| 2 | Scrum Master | 2.1 Create tasks | 2.2 Edit/complete/delete | 2.3 Filters | 2.4 Sorting |
| 3 | Developer | 3.1 Week API | 3.2 Effort totals | 3.3 Week page | 3.4 Today highlight |
| 4 | Developer | 4.1 Exam clash | 4.2 Overload | 4.3 Warnings page | 4.4 Type filter |
| 5 | CI-CD | 5.1 CI pipeline | 5.2 Coverage + BDD | 5.3 Deployment | 5.4 Release + demo |

Sprint goals and story details are in
[`docs/sprint-goals.md`](docs/sprint-goals.md).

Sprint 4 issues (one per member, open for their own commit):
[#12 delete a course](https://github.com/LolzInZaHolz/student-task-organizer/issues/12) ·
[#13 task sorting](https://github.com/LolzInZaHolz/student-task-organizer/issues/13) ·
[#14 today highlight](https://github.com/LolzInZaHolz/student-task-organizer/issues/14) ·
[#15 warning filter](https://github.com/LolzInZaHolz/student-task-organizer/issues/15) ·
[#16 release smoke test](https://github.com/LolzInZaHolz/student-task-organizer/issues/16).

## Deployment

The repository includes a Render blueprint (`render.yaml`), a `Dockerfile` and a
`Procfile`. Render builds the Docker image and runs the container.

1. Push `main` with the release changes.
2. In Render, choose **New → Blueprint**, connect this repository and apply.
3. Render builds `Dockerfile`, installs `requirements.txt` and runs
   `uvicorn main:app --host 0.0.0.0 --port $PORT`.
4. Confirm `https://<service>.onrender.com/api/health` returns `{"status":"ok"}`.
5. Put the public URL in the evaluation form and in this README.

To roll back, use **Render → Deploys → Rollback** to the previous successful
image, or revert the bad commit on `main` and redeploy.

> The in-memory store resets when the service restarts. That is acceptable for
> the MVP demo; SQLite persistence is the first post-v1.0 item.

## Release

- Version in `main.py`: `1.0.0`.
- Tag: `v1.0` on the `main` commit that passed CI and the deployed smoke test.
- Release notes: [`docs/release-notes-v1.0.md`](docs/release-notes-v1.0.md).

## Process artefacts

| Artefact | File |
| -------- | ---- |
| Definition of Done | [`docs/definition-of-done.md`](docs/definition-of-done.md) |
| Sprint goals | [`docs/sprint-goals.md`](docs/sprint-goals.md) |
| Jira backlog (24 issues, GWT) | [`docs/jira-backlog.csv`](docs/jira-backlog.csv) |
| Jira import file (4 epics + 20 stories) | [`docs/jira-import.csv`](docs/jira-import.csv) |
| Jira setup and reports | [`docs/jira-setup.md`](docs/jira-setup.md) |
| Velocity chart | [`docs/metrics/velocity.svg`](docs/metrics/velocity.svg) |
| Burndown chart | [`docs/metrics/burndown-sprint-3.svg`](docs/metrics/burndown-sprint-3.svg) |
| Sprint 4 retrospective | [`docs/sprint-4-retro.md`](docs/sprint-4-retro.md) |
| User feedback (3 users) | [`docs/user-feedback.md`](docs/user-feedback.md) |
| AI usage log | [`docs/ai-log.md`](docs/ai-log.md) |
| Demo script | [`docs/demo-script.md`](docs/demo-script.md) |
| Viva preparation | [`docs/viva-prep.md`](docs/viva-prep.md) |
| Per-member runbook | [`docs/team-playbook.md`](docs/team-playbook.md) |

## Evaluation checklist

- [x] Four MVP epics work end to end, including the exam-clash key rule.
- [x] CI runs flake8, 60 tests, 10 Gherkin scenarios and an 80% coverage gate.
- [x] `v1.0` release tag (created after the release PR merges).
- [x] Jira-ready backlog: 4 epics + 20 stories with Given-When-Then criteria.
- [x] Sprint goals for all four sprints.
- [x] Velocity and burndown charts.
- [x] Definition of Done, Sprint 4 retro, user feedback and AI log.
- [ ] Public deployment URL (owner: Member 5).
- [ ] Commits from every member (each member runs their prompt in
      `docs/team-playbook.md`).
- [ ] Ten-minute demo rehearsed with every member speaking.
