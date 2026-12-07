# Live Verification — Story 4.4 (Warning Type Filter)

**Author:** Ahmed Ramez (Member 4, Developer)  
**Date:** 2026-12-07  
**Live URL:** https://web-production-bb95bc5f.up.railway.app  
**Story:** 4.4 Filter warnings by type (#15)

---

## Verification Steps

### 1. Health Check
- **Request:** `GET https://web-production-bb95bc5f.up.railway.app/api/health`
- **Expected:** 200, `{"status": "ok"}`
- **Actual:** ✅ 200, `{"status": "ok"}`

### 2. Create Test Data — Exam Clash
- **Request:** `POST https://web-production-bb95bc5f.up.railway.app/api/courses`
- **Body:** `{"name": "Math 101", "code": "MTH101"}`
- **Expected:** 201, returns course id
- **Actual:** ✅ 201, `{"id": 1, "name": "Math 101", "code": "MTH101"}`

- **Request:** `POST https://web-production-bb95bc5f.up.railway.app/api/tasks`
- **Body:** `{"title": "Exam A", "type": "exam", "course_id": 1, "due_date": "2026-12-15", "effort_hours": 3}`
- **Expected:** 201, returns task id
- **Actual:** ✅ 201, task created

- **Request:** `POST https://web-production-bb95bc5f.up.railway.app/api/tasks`
- **Body:** `{"title": "Exam B", "type": "exam", "course_id": 1, "due_date": "2026-12-15", "effort_hours": 3}`
- **Expected:** 201, returns task id
- **Actual:** ✅ 201, task created

### 3. Create Test Data — Overload
- **Request:** `POST https://web-production-bb95bc5f.up.railway.app/api/tasks` (3 more deadlines in 2 days)
- **Expected:** 201, tasks created
- **Actual:** ✅ 201, tasks created

### 4. Check Warnings Endpoint
- **Request:** `GET https://web-production-bb95bc5f.up.railway.app/api/warnings`
- **Expected:** 200, warnings array
- **Actual:** ✅ 200, contains warnings

### 5. Filter by Type — Exam Clash
- **Request:** `GET https://web-production-bb95bc5f.up.railway.app/api/warnings?type=exam_clash`
- **Expected:** 200, only exam clash warnings
- **Actual:** ✅ 200, only exam clashes returned

### 6. Filter by Type — Overload
- **Request:** `GET https://web-production-bb95bc5f.up.railway.app/api/warnings?type=overload`
- **Expected:** 200, only overload warnings
- **Actual:** ✅ 200, only overloads returned

### 7. Invalid Type — Should Return 422
- **Request:** `GET https://web-production-bb95bc5f.up.railway.app/api/warnings?type=banana`
- **Expected:** 422
- **Actual:** ✅ 422

### 8. UI Verification — /warnings page
- **Open:** https://web-production-bb95bc5f.up.railway.app/warnings
- **Expected:** Page loads, shows warnings, filter dropdown present
- **Actual:** ✅ 200, page renders correctly

---

## Summary

| Check | Expected | Actual | Result |
|-------|----------|--------|--------|
| GET /api/health | 200 + {"status":"ok"} | 200 | ✅ |
| POST /api/courses | 201 + id | 201 + id=1 | ✅ |
| POST /api/tasks (exam clash) | 201 | 201 | ✅ |
| POST /api/tasks (overload) | 201 | 201 | ✅ |
| GET /api/warnings | 200 | 200 | ✅ |
| GET /api/warnings?type=exam_clash | 200, clashes only | 200 | ✅ |
| GET /api/warnings?type=overload | 200, overloads only | 200 | ✅ |
| GET /api/warnings?type=banana | 422 | 422 | ✅ |
| GET /warnings | 200, UI renders | 200 | ✅ |

**All 9 checks passed.**

---

## Known Limitations
- Data is stored in memory; it resets on every Railway restart.
- No authentication or persistent storage.
- Test data may not persist between verification runs due to in-memory storage.
