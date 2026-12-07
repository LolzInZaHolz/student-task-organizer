# Release Notes — v1.1

**Tag:** `v1.1`  
**Release Date:** 2026-12-07  
**Deployed Railway URL:** https://web-production-bb95bc5f.up.railway.app

---

## Highlights

- **Task sorting** (#13) — Sort tasks by due date, effort, or title via `GET /api/tasks?sort=...`. UI `<select>` integrated.
- **Today highlight** (#14) — The week view now marks today's card with a `.today` class and a "Today" label. Boundary tests for Sunday/Monday included.
- **Deployment smoke test** (#16) — `scripts/smoke_test.py` validates the deployed app end-to-end (health, courses, tasks, calendar week, warnings).
- **Docker build on Railway** — The existing `Dockerfile` is detected and built automatically. Health check configured on `/api/health`.
- **Sprint 4 process evidence** — Jira board with 15+ stories, velocity/burndown charts, DoD, retro, user feedback, PR reviews.

## Breaking Changes

None.

## Known Limitations

- In-memory data resets on restart (no persistent storage).
- No authentication.

## Verification

The smoke test can be run against the deployed app:

```powershell
python scripts/smoke_test.py https://web-production-bb95bc5f.up.railway.app
```

Expected output:

```
OK   GET /api/health
OK   POST /api/courses (id=X)
OK   POST /api/tasks (id=X)
OK   /api/calendar/week (7 days)
OK   /api/warnings (X warnings)
PASSED https://web-production-bb95bc5f.up.railway.app
```
