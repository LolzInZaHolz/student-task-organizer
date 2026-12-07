# Release notes — v1.1

**Release date:** to confirm (target: 8 December 2026)
**Tag:** `v1.1` (do not move `v1.0`)
**Deployed at:** <https://web-production-bb95bc5f.up.railway.app>

## Highlights

- **Task sorting (#13):** `GET /api/tasks?sort=due_date`, `?sort=effort` or
  `?sort=title`, with a sort control on the tasks page. Sorting composes with
  the existing course/type/completion filters.
- **Today highlight (#14):** the current day is marked in the week view, and the
  Sunday/Monday boundary is covered by regression tests.
- **Deployment smoke test (#16):** `scripts/smoke_test.py <url>` checks
  `/api/health`, creates a course and a task, reads the week and reads the
  warnings; it exits non-zero on the first failure.
- **Docker and Railway:** the app is built from the committed `Dockerfile` and
  deployed on Railway with `/api/health` as the health check.
- **Process evidence:** the Sprint 3 PO/SM rotation, the feedback-to-story
  mapping, the Sprint 4 retro and the review log are in `docs/`.

## Breaking changes

None.

## Known limitations

- Data is held in memory and resets when the service restarts or redeploys.
- There is no authentication; the app is single-user by design.
- Dates are calendar dates with no timezone handling.
- The free Railway service may sleep after inactivity; the first request can be
  slow.

## Upgrade notes

Deploy the `main` branch at the `v1.1` tag. Railway builds the `Dockerfile` and
starts `uvicorn main:app --host 0.0.0.0 --port $PORT`.

## Verification

```powershell
.\venv\Scripts\python.exe -m pytest -q
.\venv\Scripts\python.exe -m flake8 .
.\venv\Scripts\python.exe scripts\smoke_test.py https://web-production-bb95bc5f.up.railway.app
```

Expected: 67+ tests pass, coverage at or above 80%, flake8 clean, and a
`PASS <url>` line from the smoke test.

## Evidence

- CI run: add the link to the green `lint-and-test` run on `main`.
- Live health check: <https://web-production-bb95bc5f.up.railway.app/api/health> returns `{"status":"ok"}`.
- Railway deployment: add a screenshot showing **Active** and the health check.
- Tags: `v1.0` and `v1.1` on the repository.
