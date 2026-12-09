# Pull request review log

Evidence for the “pull requests reviewed with branch protection” criterion.
The `lint-and-test` check (flake8 + pytest, 80% coverage gate, Gherkin count)
is required by branch protection on `main` and `dev`, so **a pull request
cannot merge while CI is red**. The table below records what is *actually*
visible on GitHub for each PR — including the PRs where no review was left.

| PR | Story | Author | Review on GitHub | Decision | Date |
| --- | --- | --- | --- | --- | --- |
| [#20](https://github.com/LolzInZaHolz/student-task-organizer/pull/20) delete a course (`#12`) | 1.4 | Abdullah (PO) | Post-merge comment by the author (Abdullah) naming the acceptance criteria and the green CI run — **not a third-party review** | Merged | 2026-12-07 |
| [#21](https://github.com/LolzInZaHolz/student-task-organizer/pull/21) warning filter (`#15`) | 4.4 | Ahmed Ramez (Dev) | **Review by Abdullah (PO)**: checks `?type=exam_clash` / `?type=overload`, the `422` for unknown values, the unchanged JSON shape and the four new tests; CI green — **the only third-party review** | Merged | 2026-12-07 |
| [#22](https://github.com/LolzInZaHolz/student-task-organizer/pull/22) Docker + CI | 5.2 | Abdullah (PO) | Post-merge comment by the author — **not a third-party review** | Merged | 2026-12-07 |
| [#23](https://github.com/LolzInZaHolz/student-task-organizer/pull/23) Railway guide + prompts | 5.3 | Abdullah (PO) | Post-merge comment by the author — **not a third-party review** | Merged | 2026-12-07 |
| [#24](https://github.com/LolzInZaHolz/student-task-organizer/pull/24) Sprint 1–2 PO rotation | 5.3 | Abdullah (PO) | Post-merge comment by the author — **not a third-party review** | Merged | 2026-12-07 |
| [#25](https://github.com/LolzInZaHolz/student-task-organizer/pull/25) role mapping + live URL | 5.3 | Abdullah (PO) | Post-merge comment by the author — **not a third-party review** | Merged | 2026-12-07 |
| [#29](https://github.com/LolzInZaHolz/student-task-organizer/pull/29) story-branch name for 2.4 | 2.4 | Abdullah (PO) | Post-merge comment by the author — **not a third-party review** | Merged | 2026-12-07 |
| [#30](https://github.com/LolzInZaHolz/student-task-organizer/pull/30) today highlight (`#14`) | 3.4 | Nour (Dev) — code on his branch; opened and merged by Abdullah so the `Co-authored-by` trailer survives the squash | **No review or comment on GitHub.** Gated by `lint-and-test` (green, 10 scenarios) and the PO checked the diff against `features/calendar.feature` | Merged | 2026-12-07 |
| [#31](https://github.com/LolzInZaHolz/student-task-organizer/pull/31) task sorting (`#13`) | 2.4 | Eyad (SM) — sort endpoint and UI on his branch; opened and merged by Abdullah | **No review or comment on GitHub.** Gated by `lint-and-test` (green, 10 scenarios) and the PO checked the diff against `features/tasks.feature` | Merged | 2026-12-07 |
| [#32](https://github.com/LolzInZaHolz/student-task-organizer/pull/32) smoke test + v1.1 notes (`#16`) | 5.4 | Ahmed El Gendy (CI-CD) — `scripts/smoke_test.py` on his branch; opened and merged by Abdullah | **No review or comment on GitHub.** Gated by `lint-and-test` (green); the smoke script was run against the live Railway URL | Merged | 2026-12-07 |
| [#33](https://github.com/LolzInZaHolz/student-task-organizer/pull/33) live verification of the type filter | 4.4 | Ahmed Ramez (Dev) and Ahmed El Gendy (CI-CD) | **No review or comment on GitHub.** The verification record is in the PR diff (`docs/live-verification.md`) | Merged | 2026-12-07 |

## How a review is recorded

1. Open the PR, read the diff and the test output.
2. Leave a comment (or a formal review) that names the acceptance criterion
   you checked and the CI run it is green on.
3. Add the row above with the PR link.
4. Required `lint-and-test` status from branch protection always gates the
   merge; the comment/review is the *story-level* evidence on top of it.

### What the GitHub UI shows

- **#21** carries the only formal third-party review (Abdullah, PO, on Ahmed
  Ramez's PR).
- **#20 and #22–#29** carry a comment written by the PR author after merge.
  They are *not* third-party reviews.
- **#30–#33** carry **no review and no comment**. The only gate visible on them
  is the green `lint-and-test` run. The `Co-authored-by` trailers in the merge
  commits show who wrote the code.

If asked directly, say this plainly: the team relied on the required CI check
plus a verbal review for the Sprint 4 PRs, and only #21 has a recorded
third-party review. Do not claim reviews that are not on GitHub.

## Branch protection

`main` and `dev` both require the `lint-and-test` check and reject force-pushes
and branch deletion. Required approvals are set to 0 because this is a
five-person course team; the review evidence above plus green CI is the audit
trail. Because the check is required but admin enforcement is off, a maintainer
can bypass it — the team policy is that all changes go through a pull request.
