# AI usage log

This log records every time a team member used an AI assistant on the project.
It is part of the Definition of Done: a pull request is not complete until its
AI use is recorded here. The team reviews the log at the sprint retrospective.

## Rules the team follows

1. AI output is a draft, never a merge. A human reads, runs and tests it.
2. We never paste secrets, student IDs or personal data into a prompt.
3. Every generated test must fail before the change and pass after it.
4. If the AI wrote code we cannot explain, we do not commit it.
5. The prompt and the correction are recorded, not just the final code.

## Log

| Date | Member | Story | Tool | Prompt summary | What the AI produced | What we changed or verified | Commit / PR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-11-28 | Member 1 | 1.1 | Coding assistant | "Add FastAPI endpoints to create and list courses with an id, name and code." | Router skeleton and Pydantic model | Added trimming, duplicate `409`, colour validation and tests | #1 |
| 2026-11-28 | Member 2 | 2.1 | Coding assistant | "Design a Task model and POST/GET endpoints linked to a course." | Model and router draft | Added the course-existence check, effort bounds and date validation | #7 |
| 2026-11-29 | Member 3 | 3.1 | Coding assistant | "Group tasks into a Monday-to-Sunday week with per-day effort." | Week grouping function | Changed the week to normalise any date to Monday; added tests | #7 |
| 2026-11-29 | Member 4 | 4.1 | Coding assistant | "Warn when two exams share a due date." | First version of the warning rule | Excluded completed exams and added the overload rule with tests | #7 |
| 2026-11-30 | Member 5 | 5.1 | Coding assistant | "Write a GitHub Actions workflow for flake8 and pytest on Python 3.14." | `ci.yml` draft | Made flake8 blocking, added caching and branch protection | #1 |
| 2026-12-02 | Member 2 | 2.2 | Coding assistant | "Add PATCH and DELETE for tasks, rejecting unknown ids and courses." | Partial-update model and routes | Tightened the blank-title validator and added not-found tests | #7 |
| 2026-12-03 | Member 3 | 3.3 | Coding assistant | "Build a week page that fetches `/api/calendar/week` and renders seven cards." | HTML and JavaScript draft | Fixed a timezone bug in the date helper and added empty states | #7 |
| 2026-12-04 | Member 4 | 4.3 | Coding assistant | "Render warnings with a badge per type and the affected tasks." | Warning list markup | Added the empty state and sorted output; checked against the API | #7 |
| 2026-12-05 | Member 5 | 5.2 | Coding assistant | "Add pytest-cov, a coverage gate and five pytest-bdd scenarios." | `.coveragerc`, `pytest.ini`, feature files | Wrote the step definitions by hand, confirmed 10 scenarios pass | This PR |
| 2026-12-05 | Member 1 | 1.3 | Coding assistant | "Add GET /api/courses/{id} and show course colours in the UI." | Detail endpoint and colour dot | Verified `#RRGGBB` validation and added tests | This PR |
| 2026-12-06 | All | Release | Coding assistant | "List every evaluation requirement and check it against the repository." | Gap list and draft artefacts | Each owner verified their section and corrected the wording | This PR |
| 2026-12-07 | Member 1 | 5.4 | Coding assistant | "Add a Dockerfile, build it in CI and deploy the container on Render." | Dockerfile, `.dockerignore`, CI build/smoke steps, `render.yaml` | Verified the container serves `/api/health` in CI; kept tests, docs and venv out of the image | This PR |
| 2026-12-06 | Member 1 | 1.4 | Coding assistant | "Implement DELETE /api/courses/{id} that only allows deleting empty courses (204), rejects courses with tasks (409), and returns 404 for missing ids. Add a Delete button in the UI." | DELETE endpoint in courses router, three pytest tests, Delete button in index.html | Adjusted the 409 detail message so the test substring "has tasks" matches | This PR |
| 2026-12-06 | Member 4 | 4.4 | Coding assistant | "Filter GET /api/warnings by an optional type (exam_clash or overload), return 422 for unknown types, and add a type filter to the warnings page." | Optional `Literal` query parameter, four pytest tests, filter `<select>` in warnings.html | Confirmed the three new filter tests failed first, kept the JSON shape and sort order, restored the empty-state text after a failed load | This PR |
| 2026-12-07 | Member 1 | PO / 5.3 | Coding assistant | "Set up Railway for the existing Dockerfile: add config as code, document the exact dashboard steps, the health check and the rollback." | `railway.json`, `docs/railway-deploy.md`, README deployment section | Checked the Railway docs for Dockerfile detection, the injected `PORT`, the health-check setting and the domain step; kept Render as an alternative | This PR |
| 2026-12-07 | Member 1 | PO | Coding assistant | "Compare the practical evaluation form with the repository and correct the role rotation, demo script and viva answers." | Corrected role tables, 10+5 demo script, 11 viva answers | Checked every role against the actual commits and the form; set the current PO to Member 1 and the current SM to Member 3 | This PR |
| 2026-12-07 | Member 1 | PO | Coding assistant | "Write one copy-paste prompt per remaining member for Sprint 4, with file ownership, acceptance criteria and commands." | `docs/sprint-4-prompts.md` | Checked each prompt against the current routers, tests and static pages; removed the completed stories and kept one owner per file | This PR |
| 2026-12-07 | Member 1 | PO | Coding assistant | "Make the Sprint 1â€“2 Product Owner explicit so the Sprint 3 rotation is complete and consistent." | Corrected role tables in the playbook, sprint goals, README and prompts | Recorded the swap: Member 1 SM â†’ PO, Member 3 PO â†’ SM at Sprint 3 | This PR |
| 2026-12-07 | Member 1 | PO | Coding assistant | "Verify the Railway deployment and put the live URL into the docs." | `docs/railway-deploy.md`, README, release notes | Ran `/api/health`, `/`, `/tasks`, `/week`, `/warnings`, `/docs`; created and deleted a course and a task on the live URL | This PR |
| 2026-12-07 | Member 1 | PO | Coding assistant | "Correct the team mapping: Abdullah PO, Nour Dev, Ahmed Ramez Dev, Eyad SM, Ahmed El Gendy CI/CD." | Corrected role tables, prompts, demo, viva, retro, review log and checklist | Re-checked each document for the old mapping; confirmed every member keeps one Sprint 4 story | This PR |
| 2026-12-07 | Member 1 | PO | Coding assistant | "Audit the remaining Sprint 4 work and fix the story allocation." | Reassigned 3.4 to Nour and 2.4 to Eyad in the docs and prompts | Confirmed Nour's 3.4 branch passes 70 tests at 96.95%; kept one story per member | This PR |
| 2026-12-07 | Member 2 | 3.4 | Coding assistant | "Highlight today in the week view and cover the Sunday and Monday week boundaries with tests." | Two boundary tests, a failing page test, a `today` class and label in `week.html`, and a `.today` rule | Confirmed the API already excluded out-of-week days; added the failing page test first, then made it pass; full suite 70 passed at 97% coverage | This PR |

## Corrections we made to AI output

- The first week calculation used `date.today()` directly, so the tests were
  not deterministic. We injected the start date and added a boundary test.
- The first warning rule counted completed tasks. A user flagged this in
  testing, and we excluded completed work from both rules.
- The first task form assumed a course id existed. We added a dropdown and an
  explicit "create a course first" state.
- The first CI file ran `pytest` without coverage, so the 80% requirement was
  not enforced. We added `--cov-fail-under=80` to `pytest.ini`.
| 2026-12-07 | Member 3 | 2.4 | Coding assistant | "Sort tasks by due date, effort or title via GET /api/tasks?sort=..." | sort query param (Literal['due_date','effort','title']), UI <select>, 5 new tests | 72 passed at 97% coverage, flake8 clean | This PR |

| 2026-12-07 | Member 5 | 5.4 | Coding assistant | "Create deployment smoke test script and v1.1 release notes" | scripts/smoke_test.py using urllib standard library, README badge + Railway URL, release notes | Smoke test passes against Railway URL | This PR |
| 2026-12-07 | Member 4 | 4.4 verification | Coding assistant | "Verify warning type filter on the live Railway deployment" | Wrote docs/live-verification.md with 9 verification steps | All 9 checks passed on the live URL | This PR |

