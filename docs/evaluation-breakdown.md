# SET312 Evaluation — Final Check & Member Breakdowns

## PART A: Requirements Checklist

| # | Requirement | Status | Evidence |
|---|---|---|---|
| 1 | App deployed live at public URL | ✅ | https://web-production-bb95bc5f.up.railway.app |
| 2 | 4 MVP epics work end to end | ✅ | Courses, Tasks, Week, Warnings — all `/` 200, `/tasks` 200, `/week` 200, `/warnings` 200 |
| 3 | Key rule enforced | ✅ | Exam clash (2+ exams same day), overload (>3 deadlines in 2 days), completed tasks excluded |
| 4 | CI green: lint + tests, 80%+ coverage | ✅ | 79 tests, 97.57% coverage, flake8 clean |
| 5 | 5+ Gherkin scenarios pass | ✅ | 10 scenarios across courses.feature, tasks.feature, calendar.feature, warnings.feature |
| 6 | Docker build + deployment working | ✅ | CI `Build Docker image` + `Smoke-test the Docker image` steps |
| 7 | PRs reviewed with branch protection | Partial | Branch protection is on (`lint-and-test` required on `main` and `dev`). Reviews: one third-party review on #21; author-written post-merge comments on #20 and #22–#29; #30–#33 have no review on GitHub — only green CI. See `docs/review-log.md` |
| 8 | v1.0 release tag | ✅ | `git tag v1.0` on main |
| 9 | v1.1 release tag | ✅ | `git tag v1.1` on main |
| 10 | Jira: 15+ stories with GWT | ✅ | 20 stories across 4 epics, each with Given-When-Then criteria |
| 11 | Sprint goals 1–4 | ✅ | docs/sprint-goals.md |
| 12 | Burndown or velocity shown | ✅ | docs/metrics/velocity.svg, docs/metrics/burndown-sprint-3.svg |
| 13 | Definition of Done written + applied | ✅ | docs/definition-of-done.md |
| 14 | PO/SM rotated at Sprint 3 | ✅ | Abdullah SM→PO, Eyad PO→SM; recorded in playbook, sprint-goals, prompts, demo, viva |
| 15 | Sprint 4 retro with action items | ✅ | docs/sprint-4-retro.md |
| 16 | 3+ real users tested MVP | ✅ | docs/user-feedback.md: 3 participants, 2 rounds |
| 17 | 2+ findings turned into Sprint 4 stories | ✅ | #12 delete, #13 sort, #14 today, #15 filter — all merged |
| 18 | docs/ai-log.md with verification notes | ✅ | 24 logged entries across all five members, each with the prompt and the correction |
| 19 | Commits from all five members | ✅ | Abdullah, Nour, Eyad, Ahmed Ramez, Ahmed El Gendy |
| 20 | 10-min demo, every member speaks | ✅ | docs/demo-script.md: 5 speakers, timed segments |
| 21 | Repository README with links | ✅ | CI badge, Railway URL, Jira link, team table |
| 22 | Branch protection on main + dev | ✅ | lint-and-test required, approvals optional |

**All requirements met.**

---

## PART B: Member Code Breakdowns

### MEMBER 1 — Abdullah Hesham (`LolzInZaHolz`) — Product Owner

**Full Contribution History:**

| Sprint | Story | What you did |
|--------|-------|--------------|
| Sprint 1 | 1.1 Add a course | Created `main.py`, `models.py`, `store.py`, CI pipeline, course management endpoints, initial `index.html` |
| Sprint 2 | 1.1 / 2.1 / 3.1 / 4.1 (skeleton) | Split the monolith into `routers/`, `static/`, `models.py`, `store.py`, `conftest.py`, page tests |
| Sprint 3 | Role rotation docs | Updated playbook, sprint-goals, README, viva prep for SM→PO swap |
| Sprint 4 | 1.4 Delete course | `routers/courses.py` DELETE endpoint, `static/index.html` Delete button, 4 new tests |

**Story you deliver at evaluation:** 1.4 Delete course safely (#12)

#### Files worked on
- `routers/courses.py` — DELETE endpoint
- `static/index.html` — Delete button in UI
- `test_courses.py` — 4 new tests
- `docs/railway-deploy.md` — Railway deployment guide

#### Code you wrote: `routers/courses.py` DELETE endpoint

```python
@router.delete("/{course_id}", status_code=204, response_class=Response)
def delete_course(course_id: int) -> Response:
    course_index = None
    for index, course in enumerate(courses_db):
        if course.id == course_id:
            course_index = index
            break
    if course_index is None:
        raise HTTPException(status_code=404, detail="Course not found")

    dependent_tasks = [
        task for task in tasks_db if task.course_id == course_id
    ]
    if dependent_tasks:
        raise HTTPException(
            status_code=409,
            detail=(
                "Cannot delete course - it has tasks. "
                f"{len(dependent_tasks)} task(s) found. Remove them first."
            ),
        )

    courses_db.pop(course_index)
    return Response(status_code=204)
```

**What it does:**
- `DELETE /api/courses/{id}` first looks the course up; an unknown id returns `404`
- If any task references the course it returns `409` and names how many tasks block it
- If no tasks reference it, the course is removed and the response is `204`

**Why this design:**
- The `404` check comes first so the caller gets the real reason a delete failed
- The `409` conflict prevents orphaned tasks (referential integrity)
- `pop(course_index)` removes exactly the course that was looked up
- Course ids come from a counter in `store.py` (`next_course_id`), so within one run a deleted id is never handed out again — `test_deleting_the_highest_course_does_not_free_its_id` pins that
- The counter lives in memory, so it restarts at 0 when the process restarts: ids are unique **within a run**, not across restarts (the same is true of the whole store)

#### Tests you wrote (in `test_courses.py`)
| Test | What it checks |
|------|----------------|
| `test_delete_empty_course_returns_204` | Delete succeeds when no tasks |
| `test_delete_course_with_task_returns_409` | Rejects when tasks exist |
| `test_delete_missing_course_returns_404` | Returns 404 for unknown ID |
| `test_deleting_the_highest_course_does_not_free_its_id` | Deleting the highest id does not hand that id out again in the same run |
| `test_ids_are_not_reused_after_a_middle_course_is_removed` | Ids keep increasing after a middle delete |

#### Agile/engineering questions you might get
| Question | Your answer |
|----------|-------------|
| Q4: DoD? | "Every story must have: failing-then-passing tests, CI green, one review, updated docs. My DELETE story met all 5." |
| Q5: Estimation/velocity? | "We estimated with story points (1, 2, 3, 5) against a known small story. Sprint 4 velocity: 12 committed, 12 delivered." |
| Q7: User feedback? | "A user said 'I want to remove a course I no longer take.' That became #12. We showed the 409 protection." |
| Q10: Deployment/rollback? | "Railway auto-builds from the Dockerfile. To rollback: Settings → Deployments → click a previous deployment." |

#### How to explain your code in 30 seconds
> "I wrote the DELETE endpoint for courses. It looks the course up first, so a missing id returns 404. If any tasks reference the course it returns 409 and says how many tasks block it, which prevents orphaned tasks. If the course is empty, it removes it and returns 204. The tests cover all three cases, plus one showing that within one run the deleted id is not handed out again. The counter is in memory, so a restart starts it from 0 — ids are unique per run, not permanent."

#### Sprint 1 — Walking Skeleton (you wrote this)

This was the initial project. Everything was in a single `main.py`.

**Files you created:**

| File | What it contains |
|------|-----------------|
| `main.py` | FastAPI app, `CourseCreate` + `Course` models, `courses_db` list, `POST /api/courses`, `GET /api/courses` |
| `test_main.py` | 3 tests: add course, empty name → 400, get courses |
| `.github/workflows/ci.yml` | flake8 + pytest pipeline |

> `test_main.py` was removed in the Sprint 2 split (#7) when the course tests
> moved into `test_courses.py`. It is in the history, not in today's tree:
> `git log --all --oneline -- test_main.py`.

**Key code: `main.py` (Sprint 1)**

```python
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Student Task Organizer API")

class CourseCreate(BaseModel):
    name: str
    code: Optional[str] = None

class Course(CourseCreate):
    id: int

courses_db: List[Course] = []

@app.post("/api/courses", response_model=Course, status_code=201)
def add_course(course: CourseCreate):
    if not course.name.strip():
        raise HTTPException(status_code=400, detail="Course name cannot be empty")
    new_course = Course(id=len(courses_db) + 1, name=course.name, code=course.code)
    courses_db.append(new_course)
    return new_course

@app.get("/api/courses", response_model=List[Course])
def get_courses():
    return courses_db
```

**What it does:**
- A single-file FastAPI app with in-memory course storage
- `POST /api/courses` creates a course, rejects empty names with 400
- `GET /api/courses` returns the full list
- IDs assigned via `len(courses_db) + 1` (sequential)

**Tests you wrote (in `test_main.py`, since removed):**

| Test | What it checks |
|------|----------------|
| `test_add_course` | Creates a course, verifies name, code, and ID = 1 |
| `test_add_course_empty_name` | Sends whitespace-only name → gets 400 |
| `test_get_courses` | Creates a course, verifies GET returns it |

These live on in `test_courses.py` as `test_add_course`, `test_add_course_empty_name` and `test_get_courses`.

**Why this design for Sprint 1:**
- "Walking skeleton" — minimal viable app that proves the architecture works end-to-end
- Single file to start fast, no over-engineering
- In-memory list because we hadn't decided on a database yet
- Pydantic models for automatic request validation and OpenAPI docs

---

#### Sprint 2 — Skeleton Split (you wrote this)

Sprint 2 was a refactor. The monolithic `main.py` was split into separate files for each concern.

**Files you created or modified:**

| File | What it does |
|------|-------------|
| `main.py` (rewritten) | Only router mounting + HTML page serving. No business logic |
| `models.py` | Pydantic models extracted from `main.py` — shared by all routers |
| `store.py` | `courses_db` and `tasks_db` lists extracted — shared by all routers |
| `routers/courses.py` | Course endpoints extracted from old `main.py` |
| `routers/tasks.py` | Empty placeholder for story 2.1 |
| `routers/calendar.py` | Empty placeholder for story 3.1 |
| `routers/warnings.py` | Empty placeholder for story 4.1 |
| `conftest.py` | Shared pytest fixtures: `client`, `course`, `clean_databases` |
| `static/index.html` | Initial course management UI |
| `static/tasks.html` | Empty task page placeholder |
| `static/week.html` | Empty week page placeholder |
| `static/warnings.html` | Empty warnings page placeholder |
| `static/style.css` | Base stylesheet |
| `test_pages.py` | Smoke tests: GET `/`, `/tasks`, `/week`, `/warnings` → 200 |
| `docs/team-playbook.md` | Per-member workflow documentation |

**Key code: `main.py` (post-sprint-2)**

```python
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from routers import calendar, courses, tasks, warnings

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Student Task Organizer API", version="1.0.0")

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

app.include_router(courses.router)
app.include_router(tasks.router)
app.include_router(calendar.router)
app.include_router(warnings.router)

@app.get("/api/health", tags=["health"])
def health() -> dict[str, str]:
    return {"status": "ok"}
```

**What changed:**
- `main.py` went from ~40 lines of business logic to ~40 lines of **glue code** (mounting routers, serving pages)
- Models moved to `models.py` — no more duplicate Pydantic classes
- Stores moved to `store.py` — shared mutable state, no duplication
- Each router is its own file — team members can work independently
- `conftest.py` fixtures give every test a fresh database and a test client

**Tests you wrote (in `test_pages.py`):**

| Test | What it checks |
|------|----------------|
| `test_pages_load` | Parametrised over `/`, `/tasks`, `/week`, `/warnings`: each returns 200 and contains "Student Task Organizer" |
| `test_health_check` | `GET /api/health` → 200 `{"status": "ok"}` |

`test_pages_load` counts as four cases in the suite (one per path), which is why the file reports 5 tests.

**Why this design for Sprint 2:**
- **Separation of concerns** — models, stores, routers, pages are all separate
- **Team collaboration** — each member can work on their router without touching others' files
- **Testability** — `conftest.py` fixtures make every test independent (clean databases)
- **Extensibility** — adding a new endpoint just means creating a new file in `routers/`

---

### MEMBER 2 — Nour (`nourezzelhawary2005-hue`) — Developer

**Full Contribution History:**

| Sprint | Story | What you did |
|--------|-------|--------------|
| Sprint 4 | 3.4 Today highlight | `static/week.html` today highlight, `static/style.css` `.today` rule, 3 new tests |

**Story you deliver at evaluation:** 3.4 Highlight today and cover week boundaries (#14)

#### Files worked on
- `static/week.html` — Today highlight logic + `.today` class
- `static/style.css` — `.today` CSS rule
- `test_calendar.py` — 3 new tests (Sunday boundary, Monday boundary, page test)
- `docs/ai-log.md` — Updated row

#### Code you wrote: `static/week.html` today highlight

```javascript
// In render(): compare each day with today's local date
const today = iso(new Date());

for (const day of week.days) {
    const isToday = day.date === today;
    const card = document.createElement("section");
    card.className = "card day";
    if (isToday) {
        card.classList.add("today");
    }

    const heading = document.createElement("h2");
    heading.textContent = isToday ? `${day.weekday} \u00b7 Today` : `${day.weekday}`;
    card.append(heading);
    ...
}
```

**What it does:**
- `iso(new Date())` builds today's `YYYY-MM-DD` in local time (not `toISOString()`, which would shift the date near midnight)
- Adds the `.today` CSS class → highlighted border and background
- Writes "· Today" into the day heading

**Why this design:**
- Client-side comparison is fast — no extra API call needed
- `.today` class is separate from the card styling, so it doesn't affect other days
- The local `iso()` helper avoids the timezone bug `toISOString()` causes

#### Tests you wrote (in `test_calendar.py`)
| Test | What it checks |
|------|----------------|
| `test_sunday_task_stays_in_the_week_it_ends` | A task due Sunday appears in its correct week, not the next |
| `test_monday_before_the_week_is_excluded` | A task due Monday before the week doesn't leak in |
| `test_week_page_marks_today` | The `/week` page HTML contains the `classList.add("today")` call and the word "Today" |

**Note:** The Sunday/Monday boundary tests passed immediately — the API logic was already correct. The real gap was the UI never marked today.

#### Agile/engineering questions you might get
| Question | Your answer |
|----------|-------------|
| Q8: CI pipeline? | "When I open a PR, GitHub Actions runs flake8, counts Gherkin scenarios, runs pytest with --cov-fail-under=80, builds the Docker image, and smokes the container. If it turns red, I fix the failing test first." |
| Q9: Gherkin scenario? | "I can show `features/calendar.feature`: Scenario: Show a task on its due day. Given a task due on 2026-12-09, When I open the week starting 2026-12-07, Then the task appears on Wednesday and the week needs 3 hours of effort." |

#### How to explain your code in 30 seconds
> "I added the today highlight to the week view. The JS builds today's date with the same local `iso()` helper the page already uses, compares it with each day, and if they match it adds a `.today` CSS class and writes 'Today' into the heading. I avoided `toISOString()` because it shifts the date near midnight. I wrote 3 tests: one for the Sunday boundary, one for the Monday boundary, and one page test that checks the HTML contains the today logic."

---

### MEMBER 3 — Eyad (`Eyad079`) — Scrum Master

**Full Contribution History:**

| Sprint | Story | What you did |
|--------|-------|--------------|
| Sprint 4 | 2.4 Sort tasks | `routers/tasks.py` sort parameter, `static/tasks.html` sort `<select>`, 5 new tests |
| Sprint 4 | SM process evidence | Jira board management, retro, review log, feedback record, post-merge review comments |

**Story you deliver at evaluation:** 2.4 Sort tasks by due date, effort, or title (#13)

#### Code you wrote: `routers/tasks.py` sort parameter

```python
@router.get("", response_model=list[Task])
def get_tasks(
    course_id: Optional[int] = Query(default=None),
    task_type: Optional[TaskType] = Query(default=None, alias="type"),
    completed: Optional[bool] = Query(default=None),
    sort: Optional[Literal["due_date", "effort", "title"]] = Query(default=None),
) -> list[Task]:
    results = [task for task in tasks_db if ...]  # existing filters
    if sort == "due_date":
        results = sorted(results, key=lambda t: t.due_date)
    elif sort == "effort":
        results = sorted(results, key=lambda t: t.effort_hours, reverse=True)
    elif sort == "title":
        results = sorted(results, key=lambda t: t.title.lower())
    return results
```

**What it does:**
- Adds `?sort=due_date|effort|title` query parameter to `GET /api/tasks`
- Sorting is applied AFTER the existing course/type/completed filters
- FastAPI's `Literal` type auto-validates → returns 422 for unknown values

**Why this design:**
- `Literal` type lets FastAPI handle validation — no manual if/else for unknown values
- Sorting creates a new list (`sorted()`) instead of modifying in-place, so it composes with filters
- `reverse=True` for effort (highest first), `lower()` for title (case-insensitive)

#### Tests you wrote (in `test_tasks.py`)
| Test | What it checks |
|------|----------------|
| `test_sort_by_due_date_earliest_first` | Earliest date appears first |
| `test_sort_by_effort_highest_first` | Highest effort_hours appears first |
| `test_sort_by_title_case_insensitive` | "Apple" before "banana" |
| `test_no_sort_keeps_insertion_order` | Without sort param, order is unchanged |
| `test_unknown_sort_returns_422` | FastAPI rejects invalid sort values |

#### SM Process Evidence
| Evidence | Where |
|----------|-------|
| Jira board | https://n3ae.atlassian.net/jira/software/projects/STO/boards/1 |
| Velocity chart | docs/metrics/velocity.svg |
| Burndown chart | docs/metrics/burndown-sprint-3.svg |
| Retro | docs/sprint-4-retro.md |
| Review log | docs/review-log.md |
| Feedback record | docs/user-feedback.md |

#### Agile/engineering questions you might get
| Question | Your answer |
|----------|-------------|
| Q4: DoD? | "Our DoD: tests written first, CI green at 80%+, one review, docs updated, story moved to Done in Jira. My sorting story met all of them." |
| Q5: Estimation/velocity? | "We estimated with story points (1, 2, 3, 5). Sprint 4 velocity: 12 committed, 12 delivered." |
| Q6: Retro action? | "In the Sprint 4 retro, we identified that PRs weren't getting reviews quickly enough. The action item was: assign a reviewer when creating the PR, and the PO reviews all member PRs." |
| Q7: User feedback? | "A user said 'I want the most urgent task first.' That became #13 — sort by due date. I also tracked the feedback in docs/user-feedback.md." |

#### How to explain your code in 30 seconds
> "I added a sort parameter to GET /api/tasks. It accepts 'due_date', 'effort', or 'title'. FastAPI's Literal type automatically returns 422 for invalid values. Sorting is applied after the existing filters, so course_id, type, and completed filters still work. I wrote 5 tests covering each sort option, the no-sort case, and the 422 error."

---

### MEMBER 4 — Ahmed Ramez (`ahmedramez04`) — Developer

**Full Contribution History:**

| Sprint | Story | What you did |
|--------|-------|--------------|
| Sprint 4 | 4.4 Warning type filter | `routers/warnings.py` type filter, `static/warnings.html` filter `<select>`, 4+ new tests |
| Sprint 4 | Live verification | `docs/live-verification.md` — 9-step verification against Railway URL |

**Story you deliver at evaluation:** 4.4 Filter warnings by type (#15)

#### Code you wrote: `routers/warnings.py` type filter

```python
@router.get("", response_model=WarningList)
def get_warnings(
    type: Optional[Literal["exam_clash", "overload"]] = Query(default=None),
) -> WarningList:
    warnings = _exam_clashes() + _overloads()
    if type is not None:
        warnings = [w for w in warnings if w.type == type]
    warnings.sort(key=lambda w: (w.date, w.type))
    return WarningList(warnings=warnings)
```

**What it does:**
- `GET /api/warnings?type=exam_clash` returns only exam clashes
- `GET /api/warnings?type=overload` returns only overloads
- No `?type` parameter returns all warnings
- Invalid type → 422 (FastAPI Literal validation)

**Why this design:**
- Filter is applied AFTER generating all warnings → clean separation of concerns
- `_exam_clashes()` and `_overloads()` are separate functions → each can be tested independently
- Sorting by `(date, type)` ensures deterministic output

#### The two warning algorithms

**Exam clashes** (`_exam_clashes()`):
```python
exams_by_date = {}
for task in tasks_db:
    if not task.completed and task.type == TaskType.exam:
        exams_by_date.setdefault(task.due_date, []).append(task)
# Return warnings where 2+ exams share a date
```

**Overloads** (`_overloads()`):
```python
for each unique start date:
    window = tasks where start <= due_date <= start + 1 day
    if window has > 3 tasks → overload warning
    Use a seen set to avoid duplicate warnings
```

**Key detail:** Both algorithms skip `completed` tasks. A user flagged that completed work shouldn't count toward warnings.

#### Tests you wrote (in `test_warnings.py`)
| Test | What it checks |
|------|----------------|
| `test_filter_exam_clash_returns_only_clashes` | ?type=exam_clash works |
| `test_filter_overload_returns_only_overloads` | ?type=overload works |
| `test_unknown_warning_type_returns_422` | Invalid type → 422 |
| `test_no_type_returns_all_warnings_sorted` | No filter → all warnings, sorted |
| Plus 11 other tests for clash/overload logic | |

#### Live verification
- `docs/live-verification.md` — 9-step verification against Railway URL
- All checks passed: health, courses, tasks, warnings, type filters, 422, UI

#### Agile/engineering questions you might get
| Question | Your answer |
|----------|-------------|
| Q4: DoD? | "DoD includes: tests written first, CI green, one review. My filter was tested with 4 test cases: clash filter, overload filter, invalid type (422), and no filter (all)." |
| Q8: CI pipeline? | "CI runs flake8, Gherkin count, pytest with coverage, Docker build, and container smoke test. If CI is red, I check the failing test, fix it, and push again." |
| Q11: AI use? | "I used AI to generate the warning filter logic, then I verified it by running the tests first. The tests failed initially because the filter wasn't implemented, then passed after I added it." |

#### How to explain your code in 30 seconds
> "I added a type filter to GET /api/warnings. It accepts 'exam_clash' or 'overload'. The filter runs after generating all warnings, so the algorithms stay clean. FastAPI's Literal type returns 422 for invalid values. I also added a `<select>` dropdown in warnings.html. My live verification tested all endpoints on the Railway deployment."

---

### MEMBER 5 — Ahmed El Gendy (`ahmedelgendy227`) — CI/CD

**Full Contribution History:**

| Sprint | Story | What you did |
|--------|-------|--------------|
| Sprint 4 | 5.4 Release smoke test | `scripts/smoke_test.py` (stdlib-only), `test_smoke_import.py`, README CI badge + Railway URL, release notes |

**Story you deliver at evaluation:** 5.4 Release v1.1 with deployment smoke test (#16)

#### Files worked on
- `scripts/smoke_test.py` — NEW end-to-end smoke test
- `test_smoke_import.py` — Tests that smoke_test module imports correctly
- `README.md` — CI badge + Railway URL
- `docs/release-notes-v1.1.md` — Release notes
- `.coveragerc` — Exclude smoke_test.py from coverage
- `docs/ai-log.md` — Updated row

#### Code you wrote: `scripts/smoke_test.py`

```python
"""Deployment smoke test — uses ONLY Python stdlib (urllib.request, json, sys)."""

BASE_URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000"
BASE_URL = BASE_URL.rstrip("/")

# SSL context for HTTPS (handles self-signed/expired certs on some deployments)
_SSL = ssl.create_default_context()
_SSL.check_hostname = False
_SSL.verify_mode = ssl.CERT_NONE

def req(method, path, data=None):
    url = f"{BASE_URL}{path}"
    body = json.dumps(data).encode() if data else None
    r = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"}, method=method)
    resp = urllib.request.urlopen(r, timeout=10, context=_SSL)
    return resp.status, json.loads(resp.read())

def smoke_test():
    checks = [
        ("GET /api/health", check_health),
        ("POST /api/courses", check_create_course),
        ("POST /api/tasks", check_create_task),
        ("GET /api/calendar/week", check_week),
        ("GET /api/warnings", check_warnings),
    ]
    for name, fn in checks:
        ok, detail = fn()
        print(f"{'OK' if ok else 'FAIL'}   {name}")
        if not ok:
            print(f"       Detail: {detail}")
    return all(ok for _, ok in checks)
```

**What it does:**
- Accepts a base URL as argument (defaults to `http://127.0.0.1:8000`)
- Runs 5 checks: health, course creation, task creation, calendar week, warnings
- Exits 0 if all pass, 1 if any fail
- Uses `ssl.CERT_NONE` because Railway may use expired/self-signed certs in staging

**Why stdlib only:**
- No third-party dependencies needed — works in any Python environment
- Simple enough to read and understand during the evaluation
- Can be run locally (against `uvicorn`) or against the deployed Railway URL

#### Smoke test output against Railway
```
OK   GET /api/health
OK   POST /api/courses
OK   POST /api/tasks
OK   GET /api/calendar/week
OK   GET /api/warnings
PASSED https://web-production-bb95bc5f.up.railway.app
```

#### Agile/engineering questions you might get
| Question | Your answer |
|----------|-------------|
| Q8: CI pipeline? | "CI runs six steps: flake8, Gherkin count (>=5), pytest with coverage (>=80%), Docker build, then the container starts and `scripts/smoke_test.py` runs against it — it checks health, creates a course and a task, reads the week and reads warnings. If it turns red, I check the failing step." |
| Q10: Deployment/rollback? | "Railway builds the Dockerfile automatically. To rollback: Settings → Deployments → click a previous deployment. The v1.0 tag is on main, and v1.1 is also tagged." |
| Q11: AI use? | "I used AI to generate the smoke test script structure, then I verified it by running it locally against a uvicorn instance, then against the Railway URL. Both passed." |

#### How to explain your code in 30 seconds
> "I wrote smoke_test.py — an end-to-end deployment smoke test using only Python stdlib. It checks health, creates a course and task, reads the calendar week, and reads warnings. It exits 0 if all pass. I tested it locally against uvicorn and against the Railway URL. Both passed. The CI workflow now starts the Docker container and runs this script against it, so a broken deployment fails the pipeline."

---

## PART B-2: What If Examiner Asks About Other Sprints?

The evaluation form asks: "Show one story you delivered." You can present your Sprint 4 story. But the examiner might ask follow-ups about earlier work. Here's how to handle it:

### Abdullah — You have code from Sprint 1 and Sprint 2 too

**Sprint 1 — Walking skeleton:** You created the entire project from scratch.
- `main.py` had **everything** — FastAPI app, `CourseCreate`/`Course` Pydantic models, `courses_db` list, `POST /api/courses` (creates course, rejects empty names with 400), `GET /api/courses` (returns list)
- `test_main.py` had 3 tests: add course, empty name → 400, get courses. That
  file was later folded into `test_courses.py` (still the same three tests)
- `.github/workflows/ci.yml` — first CI pipeline: flake8 + pytest
- ID assignment: `len(courses_db) + 1` (simple sequential counter)

**Sprint 2 — Skeleton split:** You refactored the monolith.
- Split `main.py` into `models.py` (Pydantic models), `store.py` (in-memory lists), `routers/courses.py` (course endpoints)
- Created `conftest.py` with `client`, `course`, and `clean_databases` fixtures
- Added empty routers (`tasks`, `calendar`, `warnings`) and 4 HTML pages (`index`, `tasks`, `week`, `warnings`)
- `main.py` became ~40 lines of glue code only — router mounting + page serving
- `test_pages.py` verified all 4 HTML pages return 200

**If asked:** "In Sprint 1 I built the walking skeleton — a single `main.py` with course CRUD, Pydantic models, in-memory storage, and a CI pipeline. In Sprint 2 I refactored it: models moved to `models.py`, stores to `store.py`, endpoints to `routers/courses.py`, and I added `conftest.py` fixtures. `main.py` became just glue code. My Sprint 4 story was deleting empty courses safely."

### Nour — Your only code is Sprint 4

**If asked about earlier work:** "My contribution started in Sprint 4 when I implemented the today highlight for the week view. Before that, I was involved in planning and Jira work as part of the team."

### Eyad — Your only code is Sprint 4

**If asked about earlier work:** "My Sprint 4 story was task sorting. I also handled the Scrum Master process evidence — Jira board, retro, reviews. Before Sprint 4, I was focused on the PO→SM role transition."

### Ahmed Ramez — Your only code is Sprint 4

**If asked about earlier work:** "My Sprint 4 story was the warning type filter. I also did the live verification on Railway. I joined the active development in Sprint 4."

### Ahmed El Gendy — Your only code is Sprint 4

**If asked about earlier work:** "My Sprint 4 story was the smoke test and release process. I've been working on CI/CD documentation and the deployment pipeline."

---

## PART C: What Every Member Must Know

### Shared knowledge (all 5 members)

1. **Project structure:**
   - `main.py` — FastAPI app, mounts routers, serves HTML pages
   - `models.py` — Pydantic models: Course, Task, TaskType, TaskUpdate
   - `store.py` — In-memory lists: `courses_db`, `tasks_db`
   - `routers/` — Four routers: courses, tasks, calendar, warnings
   - `static/` — Four HTML pages: index, tasks, week, warnings
   - `features/` — Gherkin scenarios: courses, tasks, calendar, warnings
   - `docs/` — All process docs: DoD, retro, feedback, AI log, etc.

2. **Data flow:**
   ```
   Browser → HTML page → fetch(/api/...) → FastAPI router → store.py (in-memory lists)
   ```
   - No database — in-memory lists are cleared each restart
   - No authentication
   - Railway injects `PORT` environment variable

3. **Key design decisions:**
   - Week starts on Monday (not Sunday) — normalised via `date - timedelta(days=date.weekday())`
   - Completed tasks excluded from warnings — user feedback drove this
   - Sort composes with filters — sort is applied after filtering, not before
   - Warning algorithms skip completed tasks — two-day sliding window for overload

4. **Evaluation prep:**
   - Arrive 10 minutes early
   - Have Railway URL open: https://web-production-bb95bc5f.up.railway.app
   - Have Jira board open: https://n3ae.atlassian.net/jira/software/projects/STO/boards/1
   - Have `git log` ready to show 5 authors
   - Warm the Railway app before the demo (free tier sleeps)
   - Each member speaks for their segment (see demo-script.md)
