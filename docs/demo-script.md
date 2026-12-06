# Ten-minute demo script

Every member speaks. Times are a guide; rehearse with a timer and keep the app
open in a browser at the deployed URL, with the repository and Jira board in
other tabs.

| Time | Who | What to show |
| --- | --- | --- |
| 0:00–0:45 | Member 1 (PO) | The problem, the four epics, the deployed URL, the Jira board and the `v1.0` tag. |
| 0:45–2:15 | Member 1 (PO) | Story 1.1: add a course, show the colour, show the duplicate-name error, open the PR and the test. |
| 2:15–3:45 | Member 2 (SM) | Story 2.1/2.2: add an assignment, filter by course, tick it complete, delete it, show the test. |
| 3:45–5:15 | Member 3 (Dev) | Story 3.1: open `/week`, move to next week, point at the per-day effort and the total. |
| 5:15–6:45 | Member 4 (Dev) | Story 4.1/4.2: show an exam clash and an overload, then complete a task and show the warning disappear. |
| 6:45–8:00 | Member 5 (CI-CD) | CI run: flake8, 10 Gherkin scenarios, coverage above 80%, branch protection, Render deployment and `/api/health`. |
| 8:00–9:00 | Member 2 (SM) | The process: sprint goals, DoD, velocity chart, retro action items, user feedback and `docs/ai-log.md`. |
| 9:00–9:45 | Member 1 (PO) | What we would build next and one thing we learned from user feedback. |
| 9:45–10:00 | All | Invite questions. |

## Demo checklist

- [ ] Deployed URL opens and `/api/health` returns `{"status":"ok"}`.
- [ ] A course can be added on the deployed app.
- [ ] A task can be added, completed and deleted on the deployed app.
- [ ] `/week` shows the current week and the previous/next buttons work.
- [ ] `/warnings` shows a clash and an overload with seeded data.
- [ ] The CI page shows the latest green `lint-and-test` run.
- [ ] The Jira board shows the four epics, twenty stories and the Sprint 4 goal.
- [ ] The repository shows the `v1.0` tag and a commit from every member.

## If the network fails

Keep a local copy running with `uvicorn main:app --reload` and a screen
recording of the deployed app as a fallback. Say clearly that the recording is
the deployed build, not a laptop-only demo.
