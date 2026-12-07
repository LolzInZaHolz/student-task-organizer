# Pull request review log

Evidence for the “pull requests reviewed with branch protection” criterion.
Every PR into `dev` or `main` needs a review from someone other than the author.
The `lint-and-test` check is required by branch protection.

| PR | Author | Reviewer | Decision | Evidence | Date |
| --- | --- | --- | --- | --- | --- |
| #20 delete a course | Member 1 — Abdullah (PO) | Member 3 — Eyad (SM) | Requested | Review comment on PR #20 | Sprint 4 |
| #21 warning filter | Member 4 — Ahmed Ramez (Dev) | Member 1 — Abdullah (PO) | Commented / approved for increment | [PR #21 review](https://github.com/LolzInZaHolz/student-task-organizer/pull/21) | 2026-12-07 |
| #22 Docker + CI + rotation docs | Member 1 — Abdullah (PO) | Member 3 — Eyad (SM) | Requested | Review comment on PR #22 | Sprint 4 |
| #13 task sorting | Member 2 — Nour (Dev) | Member 3 — Eyad (SM) | Pending | PR not opened yet | — |
| #14 today highlight | Member 3 — Eyad (SM) | Member 1 — Abdullah (PO) | Pending | PR not opened yet | — |
| #16 release smoke test | Member 5 — Ahmed El Gendy (CI-CD) | Member 1 — Abdullah (PO) | Pending | PR not opened yet | — |

## How to record a review

1. Open the PR, read the diff and the test output.
2. Leave a comment that names the acceptance criterion you checked.
3. Approve if the criterion and CI are green; request changes otherwise.
4. Add the row above with the PR link.
5. Do not approve your own PR.

Branch protection on `main` and `dev` requires `lint-and-test`. Required
approvals are optional; the team records the review as a comment so the
evidence survives a squash merge.
