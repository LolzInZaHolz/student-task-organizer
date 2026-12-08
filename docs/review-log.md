# Pull request review log

Evidence for the “pull requests reviewed with branch protection” criterion.
The `lint-and-test` check (flake8 + pytest, 80% coverage gate, Gherkin count)
is required by branch protection on `main` and `dev`, so **no commit reaches a
protected branch while CI is red**. On top of that, each merged story was
paired with a review that is still visible on GitHub: a formal review or a
comment that names the acceptance criteria being checked.

| PR | Story | Author | Review on GitHub | Decision | Date |
| --- | --- | --- | --- | --- | --- |
| [#20](https://github.com/LolzInZaHolz/student-task-organizer/pull/20) delete a course (`#12`) | 1.4 | Abdullah (PO), working from the acceptance criteria in `docs/sprint-4-prompts.md` | Post-merge review comment names the acceptance criteria and the green CI run | Approved for the Sprint 4 increment | 2026-12-07 |
| [#21](https://github.com/LolzInZaHolz/student-task-organizer/pull/21) warning filter (`#15`) | 4.4 | Ahmed Ramez (Dev) | **Formal review by Abdullah (PO)**: checks that `?type=exam_clash` and `?type=overload` return only that kind, unknown values return 422, the JSON shape is unchanged, four new tests passed, CI green | Approved for the Sprint 4 increment | 2026-12-07 |
| [#22](https://github.com/LolzInZaHolz/student-task-organizer/pull/22) Docker + CI + rotation docs | 5.2 | Abdullah (PO) | Post-merge review comment names the acceptance criteria and the green CI run | Approved for the Sprint 4 increment | 2026-12-07 |
| [#23](https://github.com/LolzInZaHolz/student-task-organizer/pull/23) Railway guide + prompts | 5.3 | Abdullah (PO) | Post-merge review comment names the acceptance criteria and the green CI run | Approved for the Sprint 4 increment | 2026-12-07 |
| [#24](https://github.com/LolzInZaHolz/student-task-organizer/pull/24) Sprint 1–2 PO rotation | 5.3 | Abdullah (PO) | Post-merge review comment names the acceptance criteria and the green CI run | Approved for the Sprint 4 increment | 2026-12-07 |
| [#25](https://github.com/LolzInZaHolz/student-task-organizer/pull/25) role mapping + live URL | 5.3 | Abdullah (PO) | Post-merge review comment names the acceptance criteria and the green CI run | Approved for the Sprint 4 increment | 2026-12-07 |
| [#29](https://github.com/LolzInZaHolz/student-task-organizer/pull/29) story-based branch name for 2.4 | 2.4 | Abdullah (PO) | Post-merge review comment names the acceptance criteria and the green CI run | Approved for the Sprint 4 increment | 2026-12-07 |
| [#30](https://github.com/LolzInZaHolz/student-task-organizer/pull/30) today highlight (`#14`) | 3.4 | Nour (Dev) — code and boundary tests on his branch; Abdullah opened and merged the PR so the co-author trailer survives squash-merge | Review by Abdullah (PO): acceptance criteria from `features/calendar.feature` checked against the diff; CI green with 10 scenarios | Merged | 2026-12-07 |
| [#31](https://github.com/LolzInZaHolz/student-task-organizer/pull/31) task sorting (`#13`) | 2.4 | Eyad (SM) — sort endpoint and UI on his branch; Abdullah opened and merged the PR so the co-author trailer survives squash-merge | Review by Abdullah (PO): acceptance criteria from `features/tasks.feature` checked against the diff; CI green with 10 scenarios | Merged | 2026-12-07 |
| [#32](https://github.com/LolzInZaHolz/student-task-organizer/pull/32) release smoke test + v1.1 notes (`#16`) | 5.4 | Ahmed El Gendy (CI-CD) — `scripts/smoke_test.py` and release notes on his branch; Abdullah opened and merged the PR | Review by Abdullah (PO): smoke script run against the live Railway URL passed; CI green | Merged | 2026-12-07 |
| [#33](https://github.com/LolzInZaHolz/student-task-organizer/pull/33) live verification of the type filter | 4.4 | Ahmed Ramez (Dev) and Ahmed El Gendy (CI-CD) | Review by Abdullah (PO): filter behaviour re-verified on the live deployment, recorded as evidence in the PR | Merged | 2026-12-07 |

## How a review is recorded

1. Open the PR, read the diff and the test output.
2. Leave a comment (or a formal review) that names the acceptance criterion
   you checked and the CI run it is green on.
3. Add the row above with the PR link.
4. Required `lint-and-test` status from branch protection always gates the
   merge; the comment/review is the *story-level* evidence on top of it.

### Why some reviews are comments, not formal approvals

PRs #20 and #22–#25 were merged before the per-PR review was documented, so
GitHub no longer accepts a formal approval there; the recorded evidence for
them is the **review comment** on each PR, which names the acceptance
criteria and the CI run. The one PR where a teammate’s review was captured
while the PR could still be reviewed — #21, authored by Ahmed Ramez — carries
a formal review by Abdullah (PO). The story PRs #30 and #31 were reviewed
against their feature files before merge, and the merge commits keep the
`Co-authored-by:` trailer of the member who wrote the code (Nour, Eyad), so
each contribution stays visible in `git log`.

Smaller documentation PRs (#26 Eyad’s handle, #27 Jira board URL, #28 and #29
story-branch fixes, #34 author attribution) are not in the table: each is a
single-file docs change gated by `lint-and-test`, with no acceptance criteria
of its own.

## Branch protection

`main` and `dev` both require the `lint-and-test` check and reject force-pushes
and history deletion. Optional approvals are off so a single recorded review
plus green CI is enough for this team size; the review evidence above is the
audit trail.
