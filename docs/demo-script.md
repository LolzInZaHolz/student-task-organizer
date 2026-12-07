# Ten-minute demo + five-minute Q&A

The evaluation slot is **15 minutes**: a 10-minute demo and 5 minutes of
questions. Every member speaks. Times are a guide; rehearse with a timer.

Current roles (rotated at Sprint 3): **Member 3 = PO**, **Member 4 = SM**.
Members 1, 2 and 5 present their own stories as developers/CI-CD.

| Time | Who | What to show |
| --- | --- | --- |
| 0:00–0:45 | Member 3 (PO) | The problem, the four epics, the deployed URL, the Jira board and the `v1.0` tag. |
| 0:45–2:15 | Member 1 (Dev) | Story 1.1/1.4: add a course, show the colour, show the duplicate-name error, delete an empty course, show the test. |
| 2:15–3:45 | Member 2 (Dev) | Story 2.1/2.2: add an assignment, filter by course, tick it complete, delete it, show the test. |
| 3:45–5:15 | Member 3 (PO) | Story 3.1: open `/week`, move to next week, point at the per-day effort and the total. |
| 5:15–6:45 | Member 4 (SM) | Story 4.1/4.2: show an exam clash and an overload, then complete a task and show the warning disappear. |
| 6:45–8:00 | Member 5 (CI-CD) | CI run: flake8, 10 Gherkin scenarios, coverage above 80%, Docker image build, branch protection, deployment and `/api/health`. |
| 8:00–9:00 | Member 4 (SM) | The process: sprint goals, DoD, velocity chart, retro action items, user feedback and `docs/ai-log.md`. |
| 9:00–9:45 | Member 3 (PO) | What we would build next and one thing we learned from user feedback. |
| 9:45–10:00 | All | Hand over to questions. |

## Five-minute Q&A

The examiner asks each member one question about their own work and one from
the concept bank. Keep answers to about 30 seconds and hand over cleanly.

- **Own work:** have your Jira story, PR/commit and test open in tabs.
- **Definition of Done:** point to `docs/definition-of-done.md` and one item you
  actually applied.
- **Estimation/velocity:** say the story points and the completed points per
  sprint; point at the velocity chart.
- **Retro:** name one action item and the change it produced.
- **User feedback:** name the finding and the Sprint 4 story it created.
- **CI:** describe flake8 → Gherkin count → pytest with coverage → Docker build;
  if red, read the log, fix locally, push to the same branch.
- **Gherkin:** open `features/warnings.feature` and the matching step in
  `test_bdd.py`.
- **Deployment/rollback:** Docker image on Render; roll back via the Render
  deploy history or revert the bad commit on `main`.
- **AI use:** open `docs/ai-log.md`, name the prompt and say what you corrected.

## Demo checklist

- [ ] Deployed URL opens and `/api/health` returns `{"status":"ok"}`.
- [ ] A course can be added on the deployed app.
- [ ] A task can be added, completed and deleted on the deployed app.
- [ ] `/week` shows the current week and the previous/next buttons work.
- [ ] `/warnings` shows a clash and an overload with seeded data.
- [ ] The CI page shows the latest green `lint-and-test` run, including the
      Docker build step.
- [ ] The Jira board shows the four epics, twenty stories and the Sprint 4 goal.
- [ ] The repository shows the `v1.0` tag and a commit from every member.
- [ ] Every member has rehearsed their own 30-second answer.

## If the network fails

Keep a local copy running with `uvicorn main:app --reload` and a screen
recording of the deployed app as a fallback. Say clearly that the recording is
the deployed build, not a laptop-only demo.
