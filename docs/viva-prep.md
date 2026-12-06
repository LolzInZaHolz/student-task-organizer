# Viva preparation

The examiner asks each member to show a story, explain their code and its test,
and answer one Agile or engineering-practice question. Use the prompts below to
prepare; answer from your own work, not from memory of this file.

## For every member

Be ready to open:

1. Your Jira story with its Given-When-Then criteria.
2. The pull request that delivered it and your commit in the history.
3. The test file that proves it, and run `pytest -q` on the spot.

## Member 1 — Product Owner

- **Story to show:** 1.1 add and list courses (PR #1), 1.3 course detail.
- **Code to explain:** `routers/courses.py` — why duplicates return `409`, why
  the id is `max(id) + 1`, why the colour is validated as `#RRGGBB`.
- **Test to show:** `test_courses.py::test_duplicate_name_is_rejected`.
- **Process question:** *How did you decide the MVP scope?* Answer: four epics,
  one vertical slice each, chosen because a student cannot plan work without
  courses, tasks, a week view and a warning about clashes.

## Member 2 — Scrum Master

- **Story to show:** 2.1 create and list tasks, 2.2 edit/complete/delete.
- **Code to explain:** `routers/tasks.py` — `_task_index` for `404`, the
  `TaskUpdate` model for partial updates, the course-existence check.
- **Test to show:** `test_tasks.py::test_patch_effort_and_completion`.
- **Process question:** *How do you run the sprint?* Answer: one story per
  member, daily 10-minute stand-up, board updated before stand-up, PR review
  within a day, retro action items with an owner and a due date.

## Member 3 — Developer

- **Story to show:** 3.1 week view, 3.3 week page.
- **Code to explain:** `routers/calendar.py` — why any date is normalised to
  Monday, how per-day and weekly effort are summed, why the response nests days.
- **Test to show:** `test_calendar.py::test_week_normalises_any_day_to_monday`.
- **Process question:** *What is your Definition of Done?* Answer: code, tests,
  green CI, coverage at or above 80%, a working page, updated docs, a reviewed
  PR and a deployed smoke test — see `docs/definition-of-done.md`.

## Member 4 — Developer

- **Story to show:** 4.1 exam clash, 4.2 overload.
- **Code to explain:** `routers/warnings.py` — grouping exams by date, the
  two-day sliding window, why completed tasks are excluded, how duplicate
  overload windows are suppressed with a key.
- **Test to show:** `test_warnings.py::test_four_deadlines_in_two_days_is_an_overload`.
- **Process question:** *How did user feedback change the product?* Answer: a
  tester said completed exams should stop warning; we excluded completed tasks
  from both rules and added a regression test.

## Member 5 — CI-CD

- **Story to show:** 5.1 CI, 5.2 coverage and Gherkin, 5.3 deployment.
- **Code to explain:** `.github/workflows/ci.yml`, `.coveragerc`, `pytest.ini`
  and `render.yaml` — the coverage omit list, the 80% gate, the Gherkin count
  step and the health check.
- **Test to show:** the CI run and `pytest --cov` output, plus
  `features/warnings.feature`.
- **Process question:** *What does the pipeline block?* Answer: flake8 errors,
  failing tests, coverage below 80%, fewer than five Gherkin scenarios, and any
  merge to `main` or `dev` without a green `lint-and-test` check.

## Likely engineering questions

- **Why in-memory storage?** It keeps the MVP small and the tests fast; the
  store module is the single seam where a database would replace the lists.
- **Why FastAPI?** Typed request models give validation and OpenAPI docs for
  free, which made the API contract easy to test.
- **Why pytest-bdd?** The examiner asked for Gherkin, and the step definitions
  reuse the same fixtures as the unit tests, so there is one source of truth.
- **How do you know coverage is real?** `.coveragerc` omits tests, virtual
  environments and lab folders, so only application code is measured.
- **What would you do with more time?** Persist to SQLite, add authentication,
  and let users drag tasks between days.
