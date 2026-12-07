# Sprint 4 retrospective

**Date:** 7 December 2026
**Facilitator:** Member 3 — Eyad (Scrum Master, rotated at Sprint 3)
**Attendees:** Members 1–5
**Format:** Start / Stop / Continue, then action items with an owner and a
review date.

## What we shipped

| Item | Evidence |
| --- | --- |
| Story 1.4 — delete a course safely | PR #20, `DELETE /api/courses/{id}`, tests |
| Story 4.4 — filter warnings by type | PR #21, `?type=exam_clash` / `?type=overload`, tests |
| Docker image and container smoke test | `Dockerfile`, `.dockerignore`, CI steps `Build Docker image` and `Smoke-test the Docker image` |
| Railway deployment configuration | `railway.json`, <https://web-production-bb95bc5f.up.railway.app>, `docs/railway-deploy.md` |
| Sprint 3 role rotation recorded | `docs/team-playbook.md`, `docs/sprint-goals.md` |
| Feedback mapped to Sprint 4 stories | `docs/user-feedback.md`, four findings |
| Live deployment verified end to end | `/api/health`, `/`, `/tasks`, `/week`, `/warnings` all `200`; course and task created |

## What is still in progress at the retro

- Story 2.4 — task sorting (#13, Member 3 — Eyad).
- Story 3.4 — today highlight (#14, Member 2 — Nour).
- Story 5.4 — release smoke test and v1.1 notes (#16, Member 5 — Ahmed El Gendy).
- The `v1.1` tag.

The live Railway deployment is already verified; the sprint is not declared
complete until those three PRs are merged, the live smoke test passes and
`v1.0`/`v1.1` are visible on the repository.

## What went well (continue)

- Splitting the code into one router per story meant five people could work in
  parallel without merge conflicts.
- The shared `conftest.py` fixtures kept every test short and consistent.
- Running `flake8` and the Docker build as blocking CI gates caught problems
  before review.
- Pairing on the warnings rule produced the clearest Given-When-Then scenarios.
- The Sprint 3 rotation worked: the PO and SM changed without blocking delivery.

## What slowed us down (stop)

- Two pull requests sat open overnight waiting for a review. Branch protection
  requires the check but not an approval, so reviewers assumed someone else
  would merge.
- The first deployment attempt used the wrong plan and the wrong runtime; the
  team lost time before switching to Railway. The Dockerfile now removes the
  runtime ambiguity.
- Acceptance criteria were sometimes written after the code. Writing them first
  made the BDD steps almost mechanical.

## Action items

| # | Action | Owner | Due | Status | Evidence |
| --- | --- | --- | --- | --- | --- |
| 1 | Review every pull request within one working day; the SM chases stale PRs at stand-up. | Member 3 — Eyad (SM) | Next sprint | In progress | `docs/review-log.md` |
| 2 | Write Given-When-Then criteria in Jira before starting a story, and copy them into the `.feature` file first. | All members | Next sprint | Done | Jira stories and `features/` |
| 3 | Add a deployment smoke test to the release checklist: `/api/health`, add a course, add a task, open `/week`, open `/warnings`. | Member 5 (CI-CD) | Before the viva | In progress | `scripts/smoke_test.py`, CI container check |
| 4 | Record AI prompts and the corrections we made in `docs/ai-log.md` on the same day, not from memory. | All members | Ongoing | In progress | `docs/ai-log.md` |
| 5 | Keep `railway.json` and the README deployment URL in sync on every release. | Member 1 (PO) + Member 5 | Every release | Done | `railway.json`, README, live URL |

## Follow-up review

The team reviews these action items at the start of the next sprint and moves
each one to **Done** only when the evidence is visible in the repository. The
review date for this retro is the evaluation day.
