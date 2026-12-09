# Ten-minute demo + five-minute Q&A

The evaluation slot is **15 minutes**: a 10-minute demo and 5 minutes of
questions. Every member speaks. Times are a guide; rehearse with a timer.

Roles after the Sprint 3 rotation: **Member 1 (Abdullah) = Product Owner**,
**Member 2 (Nour) = Developer**, **Member 3 (Eyad) = Scrum Master**,
**Member 4 (Ahmed Ramez) = Developer**, **Member 5 (Ahmed El Gendy) = CI-CD**.

| Time | Who | What to show |
| --- | --- | --- |
| 0:00–0:45 | Member 1 (PO) | The problem, the four epics, the Railway URL, the Jira board, the `v1.0` and `v1.1` tags. |
| 0:45–2:15 | Member 1 (PO) | Story 1.1/1.4: add a course, show the colour, trigger the duplicate-name error, delete an empty course, show the `409` when a course still has tasks, point at the test. |
| 2:15–3:45 | Member 2 (Dev) | Story 3.1/3.4: open `/week`, point at today's highlighted card, move to next week, show per-day effort and the weekly total, mention the Sunday boundary test. |
| 3:45–5:15 | Member 3 (SM) | Story 2.1/2.4: add an assignment and an exam, filter by course, sort by due date then effort, tick one complete, delete one, point at the tests. |
| 5:15–6:45 | Member 4 (Dev) | Story 4.1/4.2/4.4: show an exam clash and an overload, filter to clashes only, complete a task and show the warning disappear. |
| 6:45–8:00 | Member 3 (SM) | The process: Jira board with 4 epics and 20 stories, the Sprint 4 goal, velocity, burndown, Definition of Done, one retro action, one feedback finding and the story it created, `docs/ai-log.md`. |
| 8:00–9:30 | Member 5 (CI/CD) | CI: flake8, 10 Gherkin scenarios, 79 tests and 97.57% coverage, `docker build`, the container health check, the Railway deployment, `/api/health`, the smoke-test output, branch protection, rollback. |
| 9:30–10:00 | Member 1 (PO) | What we would build next and one thing we learned from user feedback. Hand over to questions. |

## Five-minute Q&A

The examiner asks each member one question about their own work and one from
the concept bank. Keep answers to about 30 seconds and hand over cleanly.

- **Own work:** have your Jira story, PR/commit and test open in tabs.
- **Definition of Done:** point to `docs/definition-of-done.md` and one item you
  actually applied.
- **Estimation/velocity:** say the story points and the completed points per
  sprint; point at the velocity chart. Sprint 1 = 14, Sprint 2 = 21,
  Sprint 3 = 14, Sprint 4 = 12 of 12.
- **Retro:** name one action item and the change it produced.
- **User feedback:** name the finding and the Sprint 4 story it created
  (#13, #14, #15 or #12).
- **CI:** describe flake8 → Gherkin count → pytest with coverage → Docker build
  → container health check; if red, read the log, fix locally, push to the same
  branch.
- **Gherkin:** open `features/warnings.feature` and the matching step in
  `test_bdd.py`.
- **Deployment/rollback:** Railway builds the Dockerfile from `railway.json`,
  health check `/api/health`; roll back with **Deployments → Redeploy** or
  `git revert` on `main`. The `v1.0` and `v1.1` tags mark known-good commits.
- **AI use:** open `docs/ai-log.md`, name the prompt and say what you corrected.

## Demo checklist

- [ ] Railway URL opens and `/api/health` returns `{"status":"ok"}`.
- [ ] A course can be added on the live app.
- [ ] A task can be added, sorted, completed and deleted on the live app.
- [ ] `/week` shows the current week and today is highlighted.
- [ ] `/warnings` shows a clash and an overload with seeded data.
- [ ] The CI page shows the latest green `lint-and-test` run, including the
      Docker build and container smoke test.
- [ ] The Jira board shows the four epics, twenty stories and the Sprint 4 goal.
- [ ] The repository shows the `v1.0` and `v1.1` tags and a commit from every
      member.
- [ ] Every member has rehearsed their own 30-second answer.

## Seeded data for the demo

Do this **before** the examiner arrives, in the live app:

1. Add two courses: `Database Systems` (`CS201`, colour `#2563eb`) and
   `Software Engineering` (`SE301`, colour `#16a34a`).
2. Add an assignment for each course, due tomorrow, 3h and 4h.
3. Add two exams on the same date next week.
4. Add two more deadlines within two days so the overload warning appears.
5. Open `/week` and `/warnings` once to warm the service.

The in-memory store resets when the Railway service restarts, so seed the data
after the final redeploy.

## If the network fails

Keep a local copy running with `uvicorn main:app --reload` and a screen
recording of the live Railway app as a fallback. Say clearly that the recording
is the deployed build, not a laptop-only demo.
