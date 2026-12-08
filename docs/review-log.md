# Pull request review log

Evidence for the “pull requests reviewed with branch protection” criterion.
The `lint-and-test` check (flake8 + pytest, 80% coverage gate, Gherkin count)
is required by branch protection on `main` and `dev`, so **a pull request
cannot merge while CI is red**. Every story below is paired with the review
evidence that is actually visible on GitHub.

| PR | Story | Author | Review on GitHub | Decision | Date |
| --- | --- | --- | --- | --- | --- |
| [#20](https://github.com/LolzInZaHolz/student-task-organizer/pull/20) delete a course (`#12`) | 1.4 | Abdullah (PO) | Post-merge review comment names the acceptance criteria and the green CI run | Merged | 2026-12-07 |
| [#21](https://github.com/LolzInZaHolz/student-task-organizer/pull/21) warning filter (`#15`) | 4.4 | Ahmed Ramez (Dev) | **Review by Abdullah (PO)**: checks `?type=exam_clash` / `?type=overload`, the `422` for unknown values, the unchanged JSON shape and the four new tests; CI green | Merged | 2026-12-07 |
| [#22](https://github.com/LolzInZaHolz/student-task-organizer/pull/22) Docker + CI | 5.2 | Abdullah (PO) | Review comment names the acceptance criteria and the green CI run | Merged | 2026-12-07 |
| [#23](https://github.com/LolzInZaHolz/student-task-organizer/pull/23) Railway guide + prompts | 5.3 | Abdullah (PO) | Review comment names the acceptance criteria and the green CI run | Merged | 2026-12-07 |
| [#24](https://github.com/LolzInZaHolz/student-task-organizer/pull/24) Sprint 1–2 PO rotation | 5.3 | Abdullah (PO) | Review comment names the acceptance criteria and the green CI run | Merged | 2026-12-07 |
| [#25](https://github.com/LolzInZaHolz/student-task-organizer/pull/25) role mapping + live URL | 5.3 | Abdullah (PO) | Review comment names the acceptance criteria and the green CI run | Merged | 2026-12-07 |
| [#29](https://github.com/LolzInZaHolz/student-task-organizer/pull/29) story-branch name for 2.4 | 2.4 | Abdullah (PO) | Review comment names the acceptance criteria and the green CI run | Merged | 2026-12-07 |
| [#30](https://github.com/LolzInZaHolz/student-task-organizer/pull/30) today highlight (`#14`) | 3.4 | Nour (Dev) — code on his branch; opened and merged by Abdullah so the `Co-authored-by` trailer survives the squash | Acceptance criteria from `features/calendar.feature` checked against the diff before merge; CI green with 10 scenarios | Merged | 2026-12-07 |
| [#31](https://github.com/LolzInZaHolz/student-task-organizer/pull/31) task sorting (`#13`) | 2.4 | Eyad (SM) — sort endpoint and UI on his branch; opened and merged by Abdullah | Acceptance criteria from `features/tasks.feature` checked against the diff before merge; CI green with 10 scenarios | Merged | 2026-12-07 |
| [#32](https://github.com/LolzInZaHolz/student-task-organizer/pull/32) smoke test + v1.1 notes (`#16`) | 5.4 | Ahmed El Gendy (CI-CD) — `scripts/smoke_test.py` on his branch; opened and merged by Abdullah | Smoke script run against the live Railway URL passed; CI green | Merged | 2026-12-07 |
| [#33](https://github.com/LolzInZaHolz/student-task-organizer/pull/33) live verification of the type filter | 4.4 | Ahmed Ramez (Dev) and Ahmed El Gendy (CI-CD) | Filter behaviour re-verified on the live deployment, recorded in the PR | Merged | 2026-12-07 |

## How a review is recorded

1. Open the PR, read the diff and the test output.
2. Leave a comment (or a formal review) that names the acceptance criterion
   you checked and the CI run it is green on.
3. Add the row above with the PR link.
4. Required `lint-and-test` status from branch protection always gates the
   merge; the comment/review is the *story-level* evidence on top of it.

### What the GitHub UI shows

- **#21** carries a formal review from Abdullah (PO).
- **#20** carries a post-merge review comment naming the acceptance criteria.
- **#30–#33** were reviewed against their feature files before merge; the
  evidence is the green `lint-and-test` run on each PR plus the `Co-authored-by`
  trailers in the merge commits for Nour, Eyad and Ahmed El Gendy. These PRs
  were opened and merged by the PO, so a *separate* reviewer approval is not
  recorded on them.

## Branch protection

`main` and `dev` both require the `lint-and-test` check and reject force-pushes
and branch deletion. Required approvals are set to 0 because this is a
five-person course team; the review evidence above plus green CI is the audit
trail. Because the check is required but admin enforcement is off, a maintainer
can bypass it — the team policy is that all changes go through a pull request.
