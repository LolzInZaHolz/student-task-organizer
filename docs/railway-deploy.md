# Railway deployment — exact steps

Railway builds the repository's `Dockerfile` and runs the container. The
configuration is committed in `railway.json`, so the dashboard only needs the
repository, a branch and a public domain.

> The link you were given
> (`https://railway.com/project/8a251b83-.../service/0dca4b39-...`) is the
> **Railway dashboard**, not the application. The application URL looks like
> `https://<service-name>.up.railway.app`.

## 0. Current deployment (verified 7 December 2026)

| Item | Value |
| --- | --- |
| Public URL | <https://web-production-bb95bc5f.up.railway.app> |
| Health check | <https://web-production-bb95bc5f.up.railway.app/api/health> → `{"status":"ok"}` |
| Branch deployed at verification | `dev` (Sprint 4 work) |
| Healthcheck result | First probe failed while Uvicorn started; next probe returned `200 OK` |
| Pages checked | `/`, `/tasks`, `/week`, `/warnings`, `/docs` — all `200` |
| Data check | Course + task created, week returned 7 days, warnings responded, both deleted |

Use this URL in the README, the form and the smoke test. Switch the Railway
source branch to `main` only after the `dev → main` release merge.

## 1. Open the service

1. Sign in at <https://railway.com> with the GitHub account that owns the
   repository (`LolzInZaHolz`).
2. Open the project **student-task-organizer**
   (`8a251b83-dcb3-4e51-930c-c8438e8863e0`).
3. Click the service (`0dca4b39-62c5-49be-a8a5-71de55dc61cd`).
4. Open the **Deployments** tab.

## 2. Connect the repository and branch

If the service has no source yet:

1. **Settings → Source → Connect Repo**.
2. Choose **GitHub → LolzInZaHolz/student-task-organizer**.
3. Branch: **`dev`** while Sprint 4 is still being merged. Switch it to
   **`main`** for the final release.
4. Root directory: leave empty (the repository root).
5. Railway detects `Dockerfile` automatically. The build log must say
   `Using detected Dockerfile!`. `railway.json` also forces the Dockerfile
   builder, so this should not need a manual setting.

If a previous source is connected to the wrong repository, use **Change
Source** before deploying.

## 3. Check the build settings

**Settings → Build**:

| Setting | Value |
| --- | --- |
| Builder | **Dockerfile** (from `railway.json`) |
| Dockerfile path | `Dockerfile` |
| Watch paths | leave empty |

**Settings → Deploy**:

| Setting | Value |
| --- | --- |
| Healthcheck path | `/api/health` |
| Healthcheck timeout | `100` seconds |
| Restart policy | `On failure` |

Do **not** set `PORT` manually. Railway injects `PORT` at runtime and the
`Dockerfile` starts `uvicorn` with
`--host 0.0.0.0 --port ${PORT:-8000}`.

## 4. Generate the public domain

1. **Settings → Networking → Public Networking**.
2. Click **Generate Domain**.
3. Copy the generated `https://<name>.up.railway.app` URL. This is the URL for
   the README and the evaluation form.
4. Open **`<url>/api/health`**. It must return `{"status":"ok"}`.
5. Open **`<url>/`** and add a course. Then check `/tasks`, `/week` and
   `/warnings`.

> If the domain already exists, just copy it from the same screen. If the page
> says **Application failed to respond**, check that the domain's target port
> matches the port in the deployment logs (the app logs
> `Uvicorn running on http://0.0.0.0:<port>`).

## 5. Deploy

1. Click **Deploy** (or push a commit to the connected branch).
2. Watch the build log. The first build takes about 2–4 minutes.
3. Wait for the status **Active** and a green healthcheck.
4. Re-open `/api/health` and the four pages.

## 6. Switch to `main` for the release

After the `dev → main` PR is merged and `v1.1` is tagged:

1. **Settings → Source → Branch → `main`**.
2. Click **Deploy** (or push the merge commit).
3. Re-run the health check and the smoke test.

## 7. Quick smoke test (PowerShell)

```powershell
$base = "https://web-production-bb95bc5f.up.railway.app"

Invoke-RestMethod "$base/api/health"

$course = Invoke-RestMethod -Method Post "$base/api/courses" `
  -ContentType "application/json" `
  -Body '{"name":"Railway smoke test","code":"SMK101"}'

Invoke-RestMethod -Method Post "$base/api/tasks" `
  -ContentType "application/json" `
  -Body ('{"course_id":' + $course.id + ',"title":"Smoke task","type":"assignment","due_date":"2026-12-10","effort_hours":1}')

Invoke-RestMethod "$base/api/calendar/week?start=2026-12-07"
Invoke-RestMethod "$base/api/warnings"
```

A repeatable Python version is the deliverable of story **5.4** in
`scripts/smoke_test.py` (Member 5).

## 8. Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| Build log says `Railpack` instead of Dockerfile | `railway.json` not on the deployed branch, or the file is misspelled | Confirm `railway.json` is at the repository root on the connected branch; redeploy. |
| `Application failed to respond` | App not listening on `0.0.0.0` or on `$PORT` | The committed Dockerfile already does both. Check the deploy logs for the port. |
| Healthcheck fails | `/api/health` returns non-200, or the app crashes on start | Open **Deployments → View Logs**; run `docker build` locally to reproduce. |
| 502 after a successful build | Domain target port does not match the app port | **Settings → Networking →** check the domain target port against the log line `Uvicorn running on ...`. |
| Service sleeps / first request slow | Railway free tier | Open the URL 10 minutes before the demo to warm it up. |
| Data disappears after a redeploy | The store is in memory | Expected for the MVP; re-add the demo data. |

## 9. Rollback

- **Dashboard:** **Deployments →** open the last good deployment **→ Redeploy**.
- **Git:** `git revert <bad-commit>` on `main`, push, and let Railway redeploy.
- The `v1.0` and `v1.1` tags mark known-good commits.

## 10. Evidence to capture for the evaluation form

- [x] Public Railway URL pasted into `README.md` and the evaluation form.
- [x] Screenshot of `/api/health` returning `{"status":"ok"}`.
- [x] Screenshot of the Railway deployment showing **Active** and the healthcheck.
- [ ] Screenshot of the build log line `Using detected Dockerfile!`.
- [x] A course, task, week and warning created on the live URL.
