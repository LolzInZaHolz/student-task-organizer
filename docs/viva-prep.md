# Viva preparation — Part B

The examiner asks each member **two questions**: one about their own work
(questions 1–3) and one from the concept bank (4–11). Prepare your own answers;
do not read this file aloud.

Roles after the Sprint 3 rotation: **Member 1 (Abdullah) = Product Owner**,
**Member 2 (Nour) = Developer**, **Member 3 (Eyad) = Scrum Master**,
**Member 4 (Ahmed Ramez) = Developer**, **Member 5 (Ahmed El Gendy) = CI-CD**.

## Own work (questions 1–3)

### Member 1 — Product Owner (Scrum Master in Sprints 1–2)

- **Stories:** 1.1 add/list courses and 1.4 delete a course safely (issue #12,
  closed by PR #20).
- **Product work:** owns the backlog, the Jira board, the Sprint 4 goal, the
  feedback-to-story mapping and the release decision.
- **Code:** `routers/courses.py` — duplicate names return `409`, ids come from a
  counter in `store.py` (`next_course_id`), colour is validated as `#RRGGBB`, and
  delete refuses with `409` when `tasks_db` still holds a task for the course.
- **Test:** `test_courses.py::test_add_course_rejects_duplicate_name` and the
  delete tests added in Sprint 4.
- **Why this design:** the course id is the parent key for every task, so it must
  never be reused; deleting a course with tasks would orphan work, so it is
  blocked.

### Member 2 — Developer

- **Story:** 3.1 week view and 3.4 today highlight (issue #14, closed by PR #30).
- **Code:** `routers/calendar.py` — any date is normalised to the Monday of its
  week, each day sums its own effort, and the week sums the days.
  `static/week.html` compares each day with the local date and marks today.
- **Test:** `test_calendar.py::test_week_normalises_any_day_to_monday` and the
  Sunday/Monday boundary tests added in Sprint 4.
- **Why this design:** a week is a product concept, not a raw date range, so the
  API should accept any day and still return the same Monday-to-Sunday view.

### Member 3 — Scrum Master (Product Owner in Sprints 1–2)

- **Story:** 2.1 create/list tasks and 2.4 task sorting (issue #13, closed by
  PR #31).
- **Process work:** runs the ceremonies, chases reviews, maintains the retro,
  the review log and the feedback record, and presents the process evidence.
- **Code:** `routers/tasks.py` — `_task_index` turns a missing id into `404`,
  `TaskUpdate` allows partial edits, the course-existence check protects the
  relationship, and `sort` composes with the existing filters.
- **Test:** `test_tasks.py::test_patch_effort_and_completion` and the sorting
  tests added in Sprint 4.
- **Why this design:** partial updates avoid forcing the client to resend the
  whole task; sorting is a query concern and must not change the stored order.

### Member 4 — Developer

- **Stories:** 4.1 exam clash, 4.2 overload, and 4.4 warning filter (issue #15,
  closed by PR #21).
- **Verification:** re-ran the type filter on the live Railway deployment and
  recorded the checks in `docs/live-verification.md`.
- **Code:** `routers/warnings.py` — exams are grouped by date, the overload rule
  uses a two-day sliding window, completed tasks are excluded, and duplicate
  windows are suppressed with a key.
- **Test:** `test_warnings.py::test_four_deadlines_in_two_days_is_an_overload`.
- **Why this design:** the key rule is “more than three deadlines in any two
  days”; the window slides so every pair of consecutive days is checked.

### Member 5 — CI-CD

- **Stories:** 5.1 CI, 5.2 coverage/BDD, 5.3 deployment, 5.4 release (issue #16,
  closed by PR #32).
- **Code:** `.github/workflows/ci.yml`, `.coveragerc`, `pytest.ini`, `Dockerfile`,
  `railway.json` and `scripts/smoke_test.py` — coverage omits tests/labs, the
  gate is 80%, the Gherkin count must be 5+, and CI builds and smoke-tests the
  Docker image.
- **Test:** the CI run itself, the container health check and the live
  `scripts/smoke_test.py` output.
- **Why this design:** every gate runs on the same commit and the container is
  tested before deployment, so a green build is deployable evidence.

## Concept bank (questions 4–11)

### 4. What is your Definition of Done? Did your last story meet it?

`docs/definition-of-done.md`. Code, tests (happy + failure), green CI, coverage
≥80%, a working page, updated docs, a reviewed PR, and a deployed smoke test.
For your last story, name each item and show the evidence: PR, test, CI run,
coverage report, live URL.

### 5. How did you estimate this story, and what was your velocity?

The team used story points (1, 2, 3, 5) and relative sizing against a known
small story. Velocity is completed points per sprint: Sprint 1 = 14, Sprint 2 =
21, Sprint 3 = 14, Sprint 4 = 12 of 12. Point at `docs/metrics/velocity.svg` or
the Jira velocity report. If asked why Sprint 2 is higher, say the stories were
smaller and the team had learned the codebase.

### 6. Name one retro action item and what changed after it.

From `docs/sprint-4-retro.md`:
- “Review every pull request within one working day” → the SM chases stale PRs
  at stand-up and records the review in `docs/review-log.md`.
- “Write GWT criteria before code” → the Jira stories carry GWT descriptions
  and the feature files are written first.
- “Add a deployment smoke test” → CI builds the image and runs the container
  health check; `scripts/smoke_test.py` runs against the live Railway URL.

### 7. What did you learn from user feedback, and which story came out of it?

`docs/user-feedback.md`. At least two findings became Sprint 4 stories:
- “I want the most urgent task first” → 2.4 task sorting (issue #13, PR #31).
- “I cannot tell which day is today” → 3.4 today highlight (issue #14, PR #30).
- “Warnings are mixed together” → 4.4 warning type filter (issue #15, PR #21).
- “I want to remove a course I dropped” → 1.4 delete a course (issue #12, PR #20).
Name the participant, the quote and the story.

### 8. What happens in CI when you open a PR? What if it turns red?

`.github/workflows/ci.yml` runs:
1. flake8;
2. a Gherkin scenario count (must be ≥5);
3. pytest with `--cov-fail-under=80`;
4. `docker build`, then `scripts/smoke_test.py` against the running container.

If red: open the failing step's log, reproduce locally with `pytest -q` or
`flake8 .`, fix on the same branch, push; the check re-runs. Branch protection
blocks the merge until `lint-and-test` is green.

### 9. Read one Gherkin scenario and show the step code.

Open `features/warnings.feature`, read “Two exams on the same day clash”, then
open `test_bdd.py` and point at `have_two_exams`, `load_warnings` and
`exam_clash`. Explain that `scenarios(...)` binds the feature to the steps and
the `client` fixture comes from `conftest.py`.

### 10. How is the app deployed, and how would you roll back?

Railway builds the committed `Dockerfile` (configured by `railway.json`), runs
the container, and health-checks `/api/health`. The public domain is generated
in **Settings → Networking**. Rollback: **Deployments → Redeploy** the previous
good deployment, or `git revert` the bad commit on `main`, push, and let Railway
redeploy. Tags `v1.0` and `v1.1` mark the known-good commits.

### 11. Where did you use AI, and how did you check it?

`docs/ai-log.md`. For each entry, name the prompt, what the tool produced, and
what you changed. Examples: the week calculation needed a deterministic start
date; the warning rule initially counted completed tasks; CI initially ran
without a coverage gate; the first Dockerfile did not pin the runtime. Each
correction has a test.

## Rules for the room

- Have tabs open: Jira story, PR/commit, test file, CI run, live Railway app.
- Answer from your own work; if you do not know, say what you would check.
- Keep answers to about 30 seconds, then stop.
- Do not claim work you cannot explain.
