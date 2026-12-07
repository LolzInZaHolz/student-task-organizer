# Sprint 4 — copy-paste prompts for the four remaining members

Roles after the Sprint 3 rotation:

| Member | GitHub account | Sprint 1–2 role | Sprint 3–4 role | Sprint 4 story |
| --- | --- | --- | --- | --- |
| 1 | `LolzInZaHolz` (Abdullah) | Scrum Master | **Product Owner** | 1.4 delete course — merged (#20) |
| 2 | `nourezzelhawary2005-hue` | Developer | **Developer** | 2.4 task sorting (#13) |
| 3 | `ahmedelgendy227` | Developer | **Developer** | 3.4 today highlight (#14) |
| 4 | `ahmedramez04` (Ahmed Ramez) | **Product Owner** | **Scrum Master** | 4.4 warning filter — merged (#21), then process evidence |
| 5 | fifth member (CI/CD) | CI-CD | **CI-CD** | 5.4 release + smoke test (#16) |

Send each person **only their block**. Every block is self-contained and assumes
the person is working in their own clone.

> **Before you send these:** invite the fifth member as a collaborator, or tell
> them to fork the repository and open a PR from the fork. The evaluation form
> checks that five distinct accounts appear in the commit history. The four
> current collaborators are `LolzInZaHolz`, `nourezzelhawary2005-hue`,
> `ahmedelgendy227` and `ahmedramez04`.

---

## Member 2 — Developer — story 2.4 (task sorting)

````text
You are helping me deliver Sprint 4 story 2.4 in the repository at
C:\Users\<me>\Documents\student-task-organizer (GitHub:
https://github.com/LolzInZaHolz/student-task-organizer). I am Member 2, a
developer. Work only on my branch and my files.

STORY 2.4 — Sort tasks by due date, effort or title (#13)
As a student I want to sort my tasks by due date, effort or title so the most
urgent work is first.

Acceptance criteria (Given-When-Then):
- Given tasks with different due dates, When I call
  GET /api/tasks?sort=due_date, Then they are ordered earliest first.
- Given tasks with different effort, When I call GET /api/tasks?sort=effort,
  Then they are ordered highest effort first.
- Given tasks with different titles, When I call GET /api/tasks?sort=title,
  Then they are ordered alphabetically, case-insensitive.
- Given no sort parameter, When I call GET /api/tasks, Then the existing order is
  unchanged.
- Given an unknown sort value, When I call GET /api/tasks?sort=banana, Then the
  API returns 422.
- Given the tasks page, When I choose a sort option, Then the list re-fetches in
  that order and the existing filters still work.

FILES YOU OWN FOR THIS STORY:
- routers/tasks.py
- static/tasks.html
- test_tasks.py
- docs/ai-log.md (append one row for this session)
Do not edit main.py, models.py, store.py, other routers, other static pages,
conftest.py, CI files or requirements.txt.

PROCESS:
1. Run:
   git switch dev
   git pull
   git switch -c feature/2-4-task-sorting
2. Read routers/tasks.py, models.py, test_tasks.py and static/tasks.html before
   changing anything.
3. Write the failing tests in test_tasks.py first, using the existing add_task
   helper and the client/course fixtures:
   - due_date sort puts the earliest date first
   - effort sort puts the highest effort first
   - title sort is case-insensitive and alphabetical
   - no sort keeps insertion order
   - an unknown sort value returns 422
   Run: .\venv\Scripts\python.exe -m pytest -q
4. Implement sorting in GET /api/tasks. Add a query parameter named sort with
   type Optional[Literal["due_date", "effort", "title"]] and a default of None.
   Apply it AFTER the existing course_id/type/completed filters:
   - due_date: sorted(tasks, key=lambda task: task.due_date)
   - effort: sorted(tasks, key=lambda task: task.effort_hours, reverse=True)
   - title: sorted(tasks, key=lambda task: task.title.lower())
   - None: return the filtered list unchanged
   FastAPI will return 422 automatically for an unknown value.
5. Add a sort <select> to static/tasks.html next to the filters, with options
   Default, Due date, Effort, Title. Add its value to the query() function so
   the fetch URL includes sort=... only when a value is selected.
6. Run:
   .\venv\Scripts\python.exe -m pytest -q
   .\venv\Scripts\python.exe -m flake8 .
   Both must pass. Coverage must stay at or above 80%.
7. Append one row to docs/ai-log.md: date, Member 2, 2.4, tool, prompt summary,
   what the AI produced, what you changed, PR number.
8. Commit only your files:
   git add routers/tasks.py static/tasks.html test_tasks.py docs/ai-log.md
   git commit -m "feat(tasks): sort tasks by due date, effort or title"
9. Push:
   git push -u origin feature/2-4-task-sorting
   Open a PR into dev titled
   "feat(tasks): sort tasks by due date, effort or title".
   In the body put: what changed, the five tests, the commands you ran, and
   "Closes #13". Request the Scrum Master (ahmedramez04) as reviewer.
10. Wait for lint-and-test to pass, get the review, squash-merge your own PR,
    then switch to dev and pull. Tell me: PR link, CI link, test output, and the
    commit hash on dev.

CONSTRAINTS:
- Do not push to dev or main.
- Do not break the existing filters; sorting must compose with them.
- Keep lines under 120 characters.
- Show me the full diff and the test output before committing.
- If a test fails for a reason outside your files, stop and explain instead of
  editing another member's file.
````

---

## Member 3 — Developer — story 3.4 (today highlight + boundaries)

````text
You are helping me deliver Sprint 4 story 3.4 in the repository at
C:\Users\<me>\Documents\student-task-organizer (GitHub:
https://github.com/LolzInZaHolz/student-task-organizer). I am Member 3, a
developer. Work only on my branch and my files.

STORY 3.4 — Highlight today and protect week boundaries (#14)
As a student I want today highlighted in the week view, and I want tasks on the
first and last day of the week to land in the right week.

Acceptance criteria (Given-When-Then):
- Given today falls inside the displayed week, When I open /week, Then today's
  card has a visible "today" style and the heading includes "Today".
- Given a task due on the Sunday that ends the week, When I request that week,
  Then the task appears on Sunday and not in the following week.
- Given a task due on the Monday before the requested week, When I request the
  week, Then the task is not included.
- Given any date in the week, When I request the week, Then the response starts
  on that week's Monday (existing behaviour must keep passing).

FILES YOU OWN FOR THIS STORY:
- static/week.html
- static/style.css (add only a .day.today rule at the end)
- test_calendar.py
- docs/ai-log.md (append one row for this session)
Do not edit main.py, models.py, store.py, routers/, other static pages,
conftest.py, CI files or requirements.txt.

PROCESS:
1. Run:
   git switch dev
   git pull
   git switch -c feature/3-4-today-highlight
2. Read routers/calendar.py, static/week.html, static/style.css and
   test_calendar.py.
3. Add the boundary tests in test_calendar.py using the existing add_task
   helper:
   - a task due on Sunday 2026-12-13 appears in the week starting 2026-12-07
     at days[6], and is NOT in the week starting 2026-12-14
   - a task due on Monday 2026-12-07 is NOT in the week starting 2026-12-14
   Run: .\venv\Scripts\python.exe -m pytest -q
   If the API already satisfies these tests, say so in the PR — the new tests
   are the regression proof. Do not change the API response shape.
4. In static/week.html, inside render(), compare day.date with the local date:
   const today = iso(new Date());
   if (day.date === today) {
     card.classList.add("today");
     heading.textContent = `${day.weekday} · Today`;
   }
   Add a .day.today rule at the END of static/style.css, for example a stronger
   border and a subtle background using the existing --accent variable.
5. Run:
   .\venv\Scripts\python.exe -m pytest -q
   .\venv\Scripts\python.exe -m flake8 .
   Both must pass. Coverage must stay at or above 80%.
6. Start the app and check visually:
   .\venv\Scripts\python.exe -m uvicorn main:app --port 8000
   Open http://127.0.0.1:8000/week and confirm today's card is marked.
7. Append one row to docs/ai-log.md: date, Member 3, 3.4, tool, prompt summary,
   what the AI produced, what you changed, PR number.
8. Commit only your files:
   git add static/week.html static/style.css test_calendar.py docs/ai-log.md
   git commit -m "feat(calendar): highlight today and cover week boundaries"
9. Push:
   git push -u origin feature/3-4-today-highlight
   Open a PR into dev titled
   "feat(calendar): highlight today and cover week boundaries".
   In the body put: what changed, the boundary tests, the screenshot of the
   highlighted card, the commands you ran, and "Closes #14".
   Request the Product Owner (LolzInZaHolz) as reviewer.
10. Wait for lint-and-test to pass, get the review, squash-merge your own PR,
    then switch to dev and pull. Tell me: PR link, CI link, test output,
    screenshot, and the commit hash on dev.

CONSTRAINTS:
- Do not push to dev or main.
- Do not change the week API response shape.
- Keep lines under 120 characters.
- Show me the full diff and the test output before committing.
- If a test fails for a reason outside your files, stop and explain.
````

---

## Member 4 (Ahmed Ramez) — Scrum Master — process evidence

````text
You are helping me finish the Scrum Master work for Sprint 4 in the repository at
C:\Users\<me>\Documents\student-task-organizer (GitHub:
https://github.com/LolzInZaHolz/student-task-organizer). I am Member 4, the
Scrum Master (rotated at Sprint 3; I was the Product Owner in Sprints 1–2). My
code story 4.4 (#15) is already merged in PR #21. This task is process
evidence, not application code.

CONTEXT:
- Team: Member 1 = Product Owner (Abdullah, LolzInZaHolz), Member 2 = Developer,
  Member 3 = Developer, Member 4 = Scrum Master (me), Member 5 = CI/CD.
- Sprint 4 stories: #12 delete course (merged, PR #20), #15 warning filter
  (merged, PR #21), #13 task sorting (Member 2, in progress), #14 today
  highlight (Member 3, in progress), #16 release + smoke test (Member 5, in
  progress).
- The evaluation form checks: 15+ Jira stories with GWT, PO/SM rotation at
  Sprint 3, velocity/burndown, Definition of Done, Sprint 4 retro, 3+ real
  users, 2+ feedback findings turned into Sprint 4 stories, PR reviews,
  branch protection, v1.0 tag, commits from all five members.

FILES YOU OWN FOR THIS TASK:
- docs/user-feedback.md
- docs/sprint-4-retro.md
- docs/ai-log.md (append one row)
- docs/review-log.md (new, optional but recommended)
Do not edit application code, routers, static pages, tests, CI files or
README.md. The Product Owner updates the README and the release notes.

TASKS, IN THIS ORDER:

1. VERIFY JIRA (send the Product Owner the links/screenshots)
   - Open the Jira board. Confirm 4 epics and at least 20 stories, each with
     Given-When-Then acceptance criteria in the description.
   - Confirm Sprint 1–4 exist, Sprint 4 has its goal, and stories have story
     points and assignees.
   - Confirm statuses: #12 and #15 Done; #13, #14 and #16 In Progress (or Done
     once merged).
   - Open Reports → Velocity and the Sprint 4 burndown. Screenshot both.
   - Copy the board URL, the velocity report URL and the burndown URL. Send
     them to the Product Owner for the README and the evaluation form.

2. UPDATE docs/user-feedback.md
   - Keep the existing three participants (the form requires 3+ real users).
   - Add a section "Sprint 4 feedback round" with the follow-up findings from
     the team's usability sessions. Each row: participant, what they tried,
     the exact quote, the finding, the Sprint 4 story it became, and status.
   - You need at least two findings mapped to Sprint 4 stories. Use the actual
     notes the team collected. The expected mappings are:
       "I cannot tell which day is today" -> #14 today highlight
       "I want the most urgent task first" -> #13 task sorting
       "The warnings are mixed together" -> #15 warning filter
       "I dropped a course but it stayed" -> #12 delete a course
   - Do not invent quotes. If a quote is missing, ask the member who ran the
     session and record their wording.

3. UPDATE docs/sprint-4-retro.md
   - Facilitator: Member 4 (Scrum Master).
   - Add "What we shipped" with #12, #15, the Docker/CI work and the pending
     #13/#14/#16.
   - Add "What slipped and why" (be honest: the sprint is not finished yet).
   - Update each action item with a status and evidence link. Mark an item Done
     only when the evidence is visible.
   - Add the date of the retro and the attendees.

4. REVIEW EVIDENCE
   - Comment on PR #20 and PR #22 (both authored by the Product Owner) as the
     Scrum Master: acceptance criteria met, tests pass, CI green.
   - When #13, #14 and #16 are opened, review the ones you did not author and
     leave an approval or a specific comment. Do not approve your own PR.
   - Create docs/review-log.md with a table: PR, author, reviewer, review link,
     decision, date. This is the evidence for the "PRs reviewed" criterion.
   - Check branch protection:
       gh api repos/LolzInZaHolz/student-task-organizer/branches/dev/protection
     Record that lint-and-test is required. Do not change the protection rules.

5. AI LOG
   - Append one row to docs/ai-log.md for this session: date, Member 4, SM,
     tool, prompt summary, what the AI produced, what you verified, PR link.

6. DEMO AND Q&A PREP
   - Prepare a 45-second process segment: Jira board, sprint goal, velocity,
     burndown, DoD, one retro action, one feedback finding and the story it
     created.
   - Prepare 30-second answers to viva questions 5 (estimation/velocity),
     6 (retro action), and 7 (user feedback). Use docs/viva-prep.md.
   - Rehearse once with a timer.

PROCESS:
1. git switch dev
2. git pull
3. git switch -c docs/sprint-4-process
4. Make the edits above.
5. Run: .\venv\Scripts\python.exe -m pytest -q
   and: .\venv\Scripts\python.exe -m flake8 .
   Both must pass (you are not changing code, but the repo must stay green).
6. Commit:
   git add docs/user-feedback.md docs/sprint-4-retro.md docs/ai-log.md docs/review-log.md
   git commit -m "docs(sprint-4): record process evidence, feedback and retro"
7. Push: git push -u origin docs/sprint-4-process
   Open a PR into dev titled
   "docs(sprint-4): process evidence, feedback mapping and retro".
   Request the Product Owner (LolzInZaHolz) as reviewer.
8. After the review, squash-merge your own PR, switch to dev and pull.
9. Send the Product Owner: PR link, Jira board URL, velocity URL, burndown URL,
   screenshots, and the review-log link.

CONSTRAINTS:
- Do not push to dev or main.
- Do not invent user quotes or Jira statuses.
- Do not change branch protection or repository settings.
- Keep the docs facts consistent with the repository and the live app.
- If a number is unknown, write "to confirm" and ask; do not guess.
````

---

## Member 5 — CI/CD — story 5.4 (release + smoke test)

````text
You are helping me deliver Sprint 4 story 5.4 in the repository at
C:\Users\<me>\Documents\student-task-organizer (GitHub:
https://github.com/LolzInZaHolz/student-task-organizer). I am Member 5, the
CI/CD owner. Work only on my branch and my files.

STORY 5.4 — Release v1.1 with a deployment smoke test (#16)
As the CI/CD owner I want a repeatable smoke test and a public deployment so the
team can tag v1.1 with evidence that the deployed app works.

BACKGROUND:
- `v1.0` is already tagged and released on main. Do not move it.
- The app is deployed on Railway. The public URL is:
  https://<ask-the-PO-for-the-railway-url>
- Railway builds the repository Dockerfile. The config is railway.json:
  builder DOCKERFILE, healthcheckPath /api/health.
- CI already runs flake8, a Gherkin count, pytest with coverage, docker build and
  a container /api/health smoke test. Do not duplicate that work.

Acceptance criteria (Given-When-Then):
- Given a base URL, When I run scripts/smoke_test.py <url>, Then it checks
  /api/health, creates a course, creates a task, reads the week and reads the
  warnings, and exits 0 only if every check passes.
- Given a broken URL or a failing endpoint, When I run the script, Then it
  prints the failing check and exits non-zero.
- Given the Railway URL, When I run the script against it, Then all checks pass
  and the output is pasted into the PR.
- Given the README, When I open it, Then it shows the CI badge and the Railway
  deployment URL.
- Given main is green and the live smoke test passes, When the team tags v1.1,
  Then the tag points at the release commit. The Product Owner creates the tag;
  I prepare the release notes and the exact command.

FILES YOU OWN FOR THIS STORY:
- scripts/smoke_test.py (new; create the scripts/ directory)
- README.md (CI badge and the deployment URL line only)
- docs/release-notes-v1.1.md
- docs/ai-log.md (append one row)
Do not edit application code, routers, static pages, tests, conftest.py,
pytest.ini, .coveragerc, requirements.txt, railway.json or the CI workflow.

PROCESS:
1. Run:
   git switch dev
   git pull
   git switch -c feature/5-4-release-smoke-test
2. Read README.md, Dockerfile, railway.json, .github/workflows/ci.yml and main.py.
3. Write scripts/smoke_test.py using ONLY the Python standard library
   (urllib.request, json, sys, time). Accept the base URL as argv[1] and
   default to http://127.0.0.1:8000. Behaviour:
   - Normalise the base URL (strip a trailing slash).
   - GET /api/health and require {"status": "ok"}.
   - POST /api/courses with a unique name such as
     "Smoke test <timestamp>" and code "SMK101". Require 201 and an id.
   - POST /api/tasks with that course_id, title "Smoke task", type
     "assignment", due_date = today + 1 day in ISO format, effort_hours 1.
     Require 201.
   - GET /api/calendar/week?start=<the Monday of this week>. Require 200 and
     seven days.
   - GET /api/warnings. Require 200.
   - Print one line per check, for example:
       OK   /api/health
       OK   POST /api/courses (id=1)
       OK   POST /api/tasks (id=1)
       OK   /api/calendar/week (7 days)
       OK   /api/warnings
       PASS <base-url>
   - On the first failure print FAIL <check> <status/detail>, print the response
     body if there is one, and sys.exit(1). Exit 0 only after every check.
   - Use a timeout of 10 seconds per request.
4. Test locally:
   Start the server in one terminal:
     .\venv\Scripts\python.exe -m uvicorn main:app --port 8000
   In another terminal:
     .\venv\Scripts\python.exe scripts\smoke_test.py http://127.0.0.1:8000
   Then run it again immediately to prove the unique course name avoids a 409.
5. Run it against the Railway URL once the Product Owner sends it. Paste the
   full output into the PR.
6. Update README.md:
   - Add the CI badge at the top:
     [![CI](https://github.com/LolzInZaHolz/student-task-organizer/actions/workflows/ci.yml/badge.svg)](https://github.com/LolzInZaHolz/student-task-organizer/actions/workflows/ci.yml)
   - Replace the deployed-app placeholder with the Railway URL.
   - Do not rewrite other README sections.
7. Write docs/release-notes-v1.1.md:
   - Release date, tag v1.1, deployed Railway URL.
   - Highlights: task sorting (#13), today highlight (#14), the v1.1 smoke test
     (#16), Docker build on Railway, the Sprint 4 process evidence.
   - Breaking changes: none.
   - Known limitations: in-memory data resets on restart; no authentication.
   - Verification: the exact smoke-test command and its output.
8. Append one row to docs/ai-log.md: date, Member 5, 5.4, tool, prompt summary,
   what the AI produced, what you changed, PR number.
9. Run:
   .\venv\Scripts\python.exe -m pytest -q
   .\venv\Scripts\python.exe -m flake8 .
   Both must pass. The script must also pass flake8.
10. Commit only your files:
    git add scripts/smoke_test.py README.md docs/release-notes-v1.1.md docs/ai-log.md
    git commit -m "chore(release): add deployment smoke test and v1.1 notes"
11. Push:
    git push -u origin feature/5-4-release-smoke-test
    Open a PR into dev titled
    "chore(release): add deployment smoke test and v1.1 notes".
    In the body put: what changed, the local smoke-test output, the Railway
    smoke-test output, and "Closes #16". Request the Product Owner
    (LolzInZaHolz) as reviewer.
12. After the review, squash-merge your own PR, switch to dev and pull.
    Send the Product Owner: PR link, CI link, both smoke-test outputs, and the
    exact tag commands below.

AFTER THE MERGE (the Product Owner executes; give them these commands):
   git switch main
   git pull
   git tag -a v1.1 -m "v1.1: Sprint 4 polish and deployment smoke test"
   git push origin v1.1
   gh release create v1.1 --title "Student Task Organizer v1.1" --notes-file docs/release-notes-v1.1.md

CONSTRAINTS:
- Do not push to dev or main.
- Do not add third-party dependencies to the smoke test.
- Do not change Railway settings or the Railway URL.
- Do not move the v1.0 tag.
- Keep lines under 120 characters.
- Show me the full diff and the test output before committing.
- If the Railway URL is missing, stop and ask the Product Owner; do not deploy
  from your own account.
````
