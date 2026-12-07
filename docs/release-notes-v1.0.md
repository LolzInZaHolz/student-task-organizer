# Release notes — v1.0

**Release date:** 6 December 2026
**Tag:** `v1.0`
**Deployed at:** see the v1.1 release notes for the live Railway URL.

## Highlights

- Course management with colour coding and duplicate protection.
- Task management for assignments and exams, including filters, completion and
  deletion.
- A weekly calendar with per-day and weekly effort totals.
- Deadline warnings: exam clashes and more than three deadlines in two days,
  ignoring completed work.
- A browser page for every epic.
- CI gates: flake8, 60 tests, 10 Gherkin scenarios and 80%+ coverage.

## Breaking changes

None. This is the first tagged release.

## Known limitations

- Data is held in memory and resets when the service restarts.
- There is no authentication; the app is single-user by design.
- Dates are calendar dates with no timezone handling.

## Upgrade notes

Deploy the `main` branch at the `v1.0` tag. The service needs Python 3.13+ and
starts with `uvicorn main:app --host 0.0.0.0 --port $PORT`.

## Verification

- `pytest -q` — 60 passed, coverage above 80%.
- `flake8 .` — clean.
- `GET /api/health` — `{"status":"ok"}` on the deployed service.
- Smoke test on the deployed URL: add a course, add a task, open `/week` and
  `/warnings`.
