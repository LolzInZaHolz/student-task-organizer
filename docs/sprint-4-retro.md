# Sprint 4 retrospective

**Date:** 6 December 2026
**Facilitator:** Member 2 (Scrum Master)
**Format:** Start / Stop / Continue, then three action items with an owner and a
review date.

## What went well (continue)

- Splitting the code into one router per story meant five people could work in
  parallel without merge conflicts.
- The shared `conftest.py` fixtures kept every test short and consistent.
- Running `flake8` as a blocking CI gate caught style issues before review.
- Pairing on the warnings rule produced the clearest Given-When-Then scenarios.

## What slowed us down (stop)

- Two pull requests sat open overnight waiting for a review. Branch protection
  requires the check but not an approval, so reviewers assumed someone else
  would merge.
- The first deployment attempt failed because the platform defaulted to an older
  Python; we now pin the runtime in `render.yaml`.
- Acceptance criteria were sometimes written after the code. Writing them first
  made the BDD steps almost mechanical.

## Action items

| # | Action | Owner | Due | Status |
| --- | --- | --- | --- | --- |
| 1 | Review every pull request within one working day; the SM chases stale PRs at stand-up. | Member 2 (SM) | Next sprint | Open |
| 2 | Write Given-When-Then criteria in Jira before starting a story, and copy them into the `.feature` file first. | All members | Next sprint | Open |
| 3 | Add a deployment smoke test to the release checklist: `/api/health`, add a course, add a task, open `/week`, open `/warnings`. | Member 5 (CI-CD) | Before the viva | Open |
| 4 | Record AI prompts and the corrections we made in `docs/ai-log.md` on the same day, not from memory. | All members | Ongoing | Open |

## Follow-up review

The team reviews these action items at the start of the next sprint and moves
each one to **Done** only when the evidence is visible in the repository.
