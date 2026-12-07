# Team playbook — five members, four sprints

**Rule for every sprint: one story per member.** Nobody owns a whole epic, and
nobody takes two stories in the same sprint. Each story is a thin vertical
slice: router + page + tests + a pull request.

Repository: <https://github.com/LolzInZaHolz/student-task-organizer>

## Roles and allocation

| Member | Role (Sprint 1–2) | Sprint 1 | Sprint 2 | Sprint 3 | Sprint 4 (current) |
| ------ | ----------------- | -------- | -------- | -------- | ------------------ |
| 1 | Product Owner | 1.1 Courses | 1.2 Validation | 1.3 Colour/detail | **1.4 Delete a course** |
| 2 | Scrum Master | 2.1 Create tasks | 2.2 Edit/complete/delete | 2.3 Filters | **2.4 Task sorting** |
| 3 | Developer | 3.1 Week API | 3.2 Effort totals | 3.3 Week page | **3.4 Today highlight** |
| 4 | Developer | 4.1 Exam clash | 4.2 Overload | 4.3 Warnings page | **4.4 Warning type filter** |
| 5 | CI-CD | 5.1 CI pipeline | 5.2 Coverage + BDD | 5.3 Deployment | **5.4 Release + smoke test** |

### Role rotation at Sprint 3

The rubric checks that the PO and SM roles rotated at Sprint 3.

| Member | Sprint 1–2 role | Sprint 3–4 role |
| ------ | --------------- | --------------- |
| 1 | Product Owner | Developer |
| 2 | Scrum Master | Developer |
| 3 | Developer | Product Owner |
| 4 | Developer | Scrum Master |
| 5 | CI-CD | CI-CD |

Member 3 is the current Product Owner and Member 4 the current Scrum Master.
They open the demo, present the Jira board and facilitate the Sprint 4 retro;
Members 1 and 2 keep delivering stories as developers.

Sprint goals are in [`sprint-goals.md`](sprint-goals.md). Sprint 1–3 are
already merged; Sprint 4 is the work each member must deliver on their own
account so the commit history shows five contributors.

## One-time setup (each member)

1. Accept the collaborator invite:
   <https://github.com/LolzInZaHolz/student-task-organizer/settings/access>
2. Install Python 3.14 and Git.
3. Clone and set up:

   ```powershell
   cd C:\Users\<your-name>\Documents
   git clone https://github.com/LolzInZaHolz/student-task-organizer.git
   cd student-task-organizer
   py -3.14 -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   git config user.name "Your Full Name"
   git config user.email "your-github-email@example.com"
   ```

4. Confirm the baseline is green:

   ```powershell
   pytest -q
   flake8 .
   ```

   You should see **60 passed** and coverage above **80%**.

## The loop for every story

1. **Claim the issue.** Open the Sprint 4 issue on GitHub, assign yourself, and
   move it to *In progress* on the board/Jira.
2. **Update `dev`:** `git switch dev` then `git pull`.
3. **Branch:** `git switch -c feature/<story>-<slug>` (for example
   `feature/1-4-delete-course`).
4. **Read first, then change.** Read the files you own and the existing tests
   before editing. Do not touch files owned by other members.
5. **Write the failing test first.** Run `pytest -q` and watch it fail.
6. **Implement the smallest change that makes it pass.**
7. **Run the gates:** `pytest -q` and `flake8 .`.
8. **Commit in small steps:** `git add <your files>` then
   `git commit -m "feat(courses): allow deleting an empty course"`.
9. **Push and open a PR into `dev`:** `git push -u origin <branch>`. The PR
   description must include the story number, what changed, how you tested it,
   and `Closes #<issue>`. Request one teammate as reviewer.
10. **Wait for `lint-and-test`, get the review, squash-merge, delete the
    branch.** Then `git switch dev`, `git pull`, and confirm your commit is in
    `git log --oneline`.

## Shared rules

- **Never push to `main` or `dev`.** Branch protection rejects it. Always use a
  pull request.
- **Own your files.** Sprint 4 ownership is listed in each prompt. Shared files
  (`main.py`, `models.py`, `store.py`, `conftest.py`, `.github/`, `pytest.ini`,
  `.coveragerc`, `requirements.txt`) are changed only by their owner or with a
  team agreement in the issue.
- **Contract first.** The `Course` and `Task` JSON shapes in `README.md` are the
  source of truth.
- **Errors:** `404` missing, `409` conflict, `422` schema validation.
- **Dates** are ISO `YYYY-MM-DD`; effort is a number of hours.
- **One story per PR.** If you find an unrelated bug, open an issue.
- **Record AI use** in `docs/ai-log.md` in the same PR.
- **If `dev` moved:** `git fetch origin`, `git rebase origin/dev`,
  `git push --force-with-lease`.

---

# Sprint 4 prompts for your AI agent

Copy the block for your member into your AI coding agent. The prompt assumes the
agent runs in your clone of the repository and can run PowerShell commands.

## Member 1 — Product Owner — Story 1.4 (delete a course)

```text
You are helping me deliver Sprint 4 story 1.4 in the repository at
C:\Users\<me>\Documents\student-task-organizer (GitHub:
https://github.com/LolzInZaHolz/student-task-organizer). I am Member 1, the
Product Owner. Work only on my branch and my files.

STORY 1.4 — Delete a course safely
As a student I want to delete a course I no longer take, but only when it has no
tasks, so I cannot lose work by accident.

Acceptance criteria (Given-When-Then):
- Given a course with no tasks, When I DELETE /api/courses/{id}, Then the API
  returns 204 and the course disappears from GET /api/courses.
- Given a course that still has tasks, When I DELETE /api/courses/{id}, Then the
  API returns 409 with a clear detail message and the course remains.
- Given an id that does not exist, When I DELETE /api/courses/{id}, Then the API
  returns 404.
- Given the course page, When I click Delete on an empty course, Then the row is
  removed without a page reload; when the course has tasks the page shows the
  409 message.

FILES YOU OWN FOR THIS STORY:
- routers/courses.py
- static/index.html
- test_courses.py
- docs/ai-log.md (append one row for this session)
Do not edit main.py, models.py, store.py, other routers, other static pages,
conftest.py, CI files or requirements.txt.

PROCESS:
1. Run: git switch dev; git pull; git switch -c feature/1-4-delete-course
2. Read routers/courses.py, models.py, store.py, test_courses.py and
   static/index.html before changing anything.
3. Write the failing tests in test_courses.py first:
   - delete an empty course returns 204 and removes it
   - delete a course with a task returns 409
   - delete a missing course returns 404
   Run: .\venv\Scripts\python.exe -m pytest -q
4. Implement DELETE /api/courses/{id} in routers/courses.py. Import tasks_db
   from store.py to check for dependent tasks. Return 204 with an empty body.
   Use Response(status_code=204) from fastapi.
5. Add a Delete button per course row in static/index.html. Call
   fetch(`/api/courses/${id}`, {method: "DELETE"}). On 204 remove the row and
   update the count; on 409 show the detail in the existing error paragraph.
6. Run: .\venv\Scripts\python.exe -m pytest -q
   and: .\venv\Scripts\python.exe -m flake8 .
   Both must pass. Coverage must stay at or above 80%.
7. Append one row to docs/ai-log.md describing this prompt, what you produced
   and what I corrected.
8. Commit with: git add routers/courses.py static/index.html test_courses.py docs/ai-log.md
   git commit -m "feat(courses): delete an empty course safely"
9. Push: git push -u origin feature/1-4-delete-course
   Then tell me the PR link and the exact commands I should run to open the PR
   into dev with "Closes #12".

CONSTRAINTS:
- Do not push to dev or main.
- Do not change the JSON contract for Course.
- Keep lines under 120 characters.
- Show me the full diff and the test output before committing.
- If a test fails for a reason outside my files, stop and explain instead of
  editing another member's file.
```

## Member 2 — Scrum Master — Story 2.4 (task sorting)

```text
You are helping me deliver Sprint 4 story 2.4 in the repository at
C:\Users\<me>\Documents\student-task-organizer (GitHub:
https://github.com/LolzInZaHolz/student-task-organizer). I am Member 2, the
Scrum Master. Work only on my branch and my files.

STORY 2.4 — Sort tasks and improve empty states
As a student I want to sort my tasks by due date, effort or title so the most
urgent work is first.

Acceptance criteria (Given-When-Then):
- Given tasks with different due dates, When I call GET /api/tasks?sort=due_date,
  Then they are ordered earliest first.
- Given tasks with different effort, When I call GET /api/tasks?sort=effort,
  Then they are ordered highest effort first.
- Given tasks with different titles, When I call GET /api/tasks?sort=title,
  Then they are ordered alphabetically, case-insensitive.
- Given no sort parameter, When I call GET /api/tasks, Then the existing order is
  unchanged.
- Given an unknown sort value, When I call GET /api/tasks?sort=banana, Then the
  API returns 422.
- Given the tasks page, When I choose a sort option, Then the list re-fetches and
  the empty state still appears when no tasks match.

FILES YOU OWN FOR THIS STORY:
- routers/tasks.py
- static/tasks.html
- test_tasks.py
- docs/ai-log.md (append one row)
Do not edit main.py, models.py, store.py, other routers, other static pages,
conftest.py, CI files or requirements.txt.

PROCESS:
1. Run: git switch dev; git pull; git switch -c feature/2-4-task-sorting
2. Read routers/tasks.py, models.py, test_tasks.py and static/tasks.html.
3. Write failing tests in test_tasks.py for each acceptance criterion. Use the
   existing add_task helper and the client/course fixtures.
4. Implement sorting in GET /api/tasks with a Literal or Enum query parameter
   named sort. Allowed values: due_date, effort, title. Default keeps current
   order. Unknown values must produce 422 automatically.
5. Add a sort <select> to static/tasks.html next to the filters, with options
   Default, Due date, Effort, Title. Include the value in the query string built
   by the existing query() function.
6. Run: .\venv\Scripts\python.exe -m pytest -q
   and: .\venv\Scripts\python.exe -m flake8 .
   Both must pass and coverage must stay at or above 80%.
7. Append one row to docs/ai-log.md.
8. Commit: git add routers/tasks.py static/tasks.html test_tasks.py docs/ai-log.md
   git commit -m "feat(tasks): sort tasks by due date, effort or title"
9. Push: git push -u origin feature/2-4-task-sorting
   Then give me the PR link and the commands to open the PR into dev with
   "Closes #13".

CONSTRAINTS:
- Do not push to dev or main.
- Do not break the existing filters (course_id, type, completed); sorting must
  compose with them.
- Keep lines under 120 characters.
- Show me the full diff and test output before committing.
- If a test fails for a reason outside my files, stop and explain.
```

## Member 3 — Developer — Story 3.4 (today highlight and boundaries)

```text
You are helping me deliver Sprint 4 story 3.4 in the repository at
C:\Users\<me>\Documents\student-task-organizer (GitHub:
https://github.com/LolzInZaHolz/student-task-organizer). I am Member 3, a
developer. Work only on my branch and my files.

STORY 3.4 — Highlight today and protect week boundaries
As a student I want today highlighted in the week view, and I want tasks on the
first and last day of the week to land in the right week.

Acceptance criteria (Given-When-Then):
- Given today falls inside the displayed week, When I open /week, Then today's
  card has a visible "today" style and the label Today.
- Given a task due on the Sunday that ends the week, When I request that week,
  Then the task appears on Sunday and not in the following week.
- Given a task due on the Monday before the requested week, When I request the
  week, Then the task is not included.
- Given any date in the week, When I request the week, Then the response starts
  on that week's Monday (existing behaviour must keep passing).

FILES YOU OWN FOR THIS STORY:
- static/week.html
- static/style.css (add only a .today rule at the end)
- test_calendar.py
- docs/ai-log.md (append one row)
Do not edit main.py, models.py, store.py, routers/, other static pages,
conftest.py, CI files or requirements.txt.

PROCESS:
1. Run: git switch dev; git pull; git switch -c feature/3-4-today-highlight
2. Read routers/calendar.py, static/week.html, static/style.css and
   test_calendar.py.
3. Add failing tests in test_calendar.py:
   - a task on Sunday 2026-12-13 appears in the week starting 2026-12-07 and
     not in the week starting 2026-12-14
   - a task on Monday 2026-12-07 is not in the week starting 2026-12-14
4. Run the tests and confirm they fail or prove the gap.
5. In static/week.html, compare each day.date with today's local date and add
   the class "today" to that card, plus a "Today" label. Add a .today rule at
   the end of static/style.css (for example a stronger border and background).
6. Run: .\venv\Scripts\python.exe -m pytest -q
   and: .\venv\Scripts\python.exe -m flake8 .
   Both must pass and coverage must stay at or above 80%.
7. Append one row to docs/ai-log.md.
8. Commit: git add static/week.html static/style.css test_calendar.py docs/ai-log.md
   git commit -m "feat(calendar): highlight today and cover week boundaries"
9. Push: git push -u origin feature/3-4-today-highlight
   Then give me the PR link and the commands to open the PR into dev with
   "Closes #14".

CONSTRAINTS:
- Do not push to dev or main.
- Do not change the week API response shape.
- Keep lines under 120 characters.
- Show me the full diff and test output before committing.
- If a test fails for a reason outside my files, stop and explain.
```

## Member 4 — Developer — Story 4.4 (warning type filter)

```text
You are helping me deliver Sprint 4 story 4.4 in the repository at
C:\Users\<me>\Documents\student-task-organizer (GitHub:
https://github.com/LolzInZaHolz/student-task-organizer). I am Member 4, a
developer. Work only on my branch and my files.

STORY 4.4 — Filter warnings by type
As a student I want to filter warnings to exam clashes or overloads so I can
focus on one kind of risk at a time.

Acceptance criteria (Given-When-Then):
- Given both clash and overload warnings exist, When I call
  GET /api/warnings?type=exam_clash, Then only exam clashes are returned.
- Given both kinds exist, When I call GET /api/warnings?type=overload, Then only
  overloads are returned.
- Given no type parameter, When I call GET /api/warnings, Then all warnings are
  returned sorted by date as today.
- Given an unknown type, When I call GET /api/warnings?type=banana, Then the API
  returns 422.
- Given the warnings page, When I choose a type filter, Then the list updates and
  the empty state still works.

FILES YOU OWN FOR THIS STORY:
- routers/warnings.py
- static/warnings.html
- test_warnings.py
- docs/ai-log.md (append one row)
Do not edit main.py, models.py, store.py, other routers, other static pages,
conftest.py, CI files or requirements.txt.

PROCESS:
1. Run: git switch dev; git pull; git switch -c feature/4-4-warning-filter
2. Read routers/warnings.py, models.py, test_warnings.py and
   static/warnings.html.
3. Write failing tests in test_warnings.py using the existing add_deadline and
   warnings helpers:
   - filter exam_clash returns only clashes
   - filter overload returns only overloads
   - unknown type returns 422
   - no type returns everything
4. Implement the filter with an Optional Literal query parameter named type on
   GET /api/warnings. Filter after combining _exam_clashes() and _overloads(),
   then sort by date and type.
5. Add a filter <select> to static/warnings.html (All, Exam clashes, Overloads)
   and include it in the fetch URL.
6. Run: .\venv\Scripts\python.exe -m pytest -q
   and: .\venv\Scripts\python.exe -m flake8 .
   Both must pass and coverage must stay at or above 80%.
7. Append one row to docs/ai-log.md.
8. Commit: git add routers/warnings.py static/warnings.html test_warnings.py docs/ai-log.md
   git commit -m "feat(warnings): filter by warning type"
9. Push: git push -u origin feature/4-4-warning-filter
   Then give me the PR link and the commands to open the PR into dev with
   "Closes #15".

CONSTRAINTS:
- Do not push to dev or main.
- Do not change the warning JSON shape.
- Keep lines under 120 characters.
- Show me the full diff and test output before committing.
- If a test fails for a reason outside my files, stop and explain.
```

## Member 5 — CI-CD — Story 5.4 (release, smoke test, deployment)

```text
You are helping me deliver Sprint 4 story 5.4 in the repository at
C:\Users\<me>\Documents\student-task-organizer (GitHub:
https://github.com/LolzInZaHolz/student-task-organizer). I am Member 5, the
CI-CD owner. Work only on my branch and my files.

STORY 5.4 — Release v1.0 with a deployment smoke test
As the CI-CD owner I want a repeatable smoke test and a public deployment so the
team can tag v1.0 with evidence that the deployed app works.

Acceptance criteria (Given-When-Then):
- Given a base URL, When I run scripts/smoke_test.py <url>, Then it checks
  /api/health, creates a course, creates a task, reads the week and reads the
  warnings, and exits 0 only if every check passes.
- Given a broken URL or a failing endpoint, When I run the script, Then it prints
  the failing check and exits non-zero.
- Given the repository README, When I open it, Then it shows the CI badge and the
  public deployment URL.
- Given main is green and the deployed smoke test passes, When the team tags
  v1.0, Then the tag points at the release commit.

FILES YOU OWN FOR THIS STORY:
- scripts/smoke_test.py (new)
- README.md (CI badge and deployment URL only)
- docs/release-notes-v1.0.md (add the live URL)
- docs/ai-log.md (append one row)
Do not edit application code, other routers, other static pages, conftest.py,
pytest.ini, .coveragerc or requirements.txt.

PROCESS:
1. Run: git switch dev; git pull; git switch -c feature/5-4-release-smoke-test
2. Read README.md, render.yaml, .github/workflows/ci.yml and main.py.
3. Write scripts/smoke_test.py using only the standard library (urllib.request
   and json) so it needs no extra dependency. Accept the base URL as argv[1],
   default to http://127.0.0.1:8000. Print one line per check and exit 1 on the
   first failure. Use a unique course name per run (for example with a
   timestamp) to avoid duplicate 409s.
4. Test it locally: start the server with
   .\venv\Scripts\python.exe -m uvicorn main:app --port 8000
   then run .\venv\Scripts\python.exe scripts\smoke_test.py http://127.0.0.1:8000
5. Add the CI badge and the deployment URL placeholder to README.md. Add the
   Render deployment steps to docs/release-notes-v1.0.md.
6. Run: .\venv\Scripts\python.exe -m pytest -q
   and: .\venv\Scripts\python.exe -m flake8 .
   Both must pass.
7. Append one row to docs/ai-log.md.
8. Commit: git add scripts/smoke_test.py README.md docs/release-notes-v1.0.md docs/ai-log.md
   git commit -m "chore(release): add deployment smoke test and v1.0 notes"
9. Push: git push -u origin feature/5-4-release-smoke-test
   Then give me the PR link and the commands to open the PR into dev with
   "Closes #16".

AFTER THE PR MERGES (I will do these, but tell me the exact commands):
- Deploy main on Render using render.yaml.
- Run scripts/smoke_test.py against the public URL.
- Tag: git switch main; git pull; git tag -a v1.0 -m "v1.0"; git push origin v1.0
- Create a GitHub release from the tag.

CONSTRAINTS:
- Do not push to dev or main.
- Do not add third-party dependencies.
- Keep lines under 120 characters.
- Show me the full diff and test output before committing.
- If a test fails for a reason outside my files, stop and explain.
```

---

## Demo and viva

- Ten-minute demo: [`demo-script.md`](demo-script.md).
- Per-member viva questions and answers: [`viva-prep.md`](viva-prep.md).

## When something goes wrong

| Symptom | Fix |
| ------- | --- |
| `git push` rejected on `dev`/`main` | You are on a protected branch. Create `feature/...` and open a PR. |
| CI red, local green | Check Python 3.14 and that `requirements.txt` is unchanged. Click **Details**. |
| `ModuleNotFoundError` | Activate the venv, then `pip install -r requirements.txt`. |
| Merge conflict | You edited a file you do not own. Ask the owner in the PR, or rebase and keep their version. |
| Test sees another test's data | `conftest.py` clears both stores automatically; do not add global lists. |
| Coverage below 80% | Add tests for the missed lines shown by `pytest -q`, or ask whether the line is really reachable. |
