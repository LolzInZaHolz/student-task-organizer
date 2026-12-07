# Pull request review log

Evidence for the “pull requests reviewed with branch protection” criterion.
Every PR into `dev` or `main` needs a review from someone other than the author.
The `lint-and-test` check is required by branch protection.

| PR | Author | Reviewer | Decision | Evidence | Date |
| --- | --- | --- | --- | --- | --- |
| #20 delete a course | Member 1 — Abdullah (PO) | Member 3 — Eyad (SM) | Pending post-merge review | No review comment on PR #20 yet | — |
| #21 warning filter | Member 4 — Ahmed Ramez (Dev) | Member 1 — Abdullah (PO) | Commented / approved for increment | [PR #21 review](https://github.com/LolzInZaHolz/student-task-organizer/pull/21) | 2026-12-07 |
| #22 Docker + CI + rotation docs | Member 1 — Abdullah (PO) | Member 3 — Eyad (SM) | Pending post-merge review | No review comment on PR #22 yet | — |
| #23 Railway guide + prompts | Member 1 — Abdullah (PO) | Member 3 — Eyad (SM) | Pending post-merge review | No review comment on PR #23 yet | — |
| #24 Sprint 1–2 PO rotation | Member 1 — Abdullah (PO) | Member 3 — Eyad (SM) | Pending post-merge review | No review comment on PR #24 yet | — |
| #25 role mapping + live URL | Member 1 — Abdullah (PO) | Member 3 — Eyad (SM) | Pending post-merge review | No review comment on PR #25 yet | — |
| #13 task sorting | Member 2 — Nour (Dev) | Member 3 — Eyad (SM) | Pending | PR not opened yet | — |
| #14 today highlight | Member 3 — Eyad (SM) | Member 1 — Abdullah (PO) | Branch pushed; PR not opened | `feature/3-4-today-highlight` | — |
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

## Post-merge reviews

PRs #20, #22, #23, #24 and #25 are already merged, so GitHub no longer accepts a
formal approval on them. The reviewer can still leave a **comment** on the PR
that names the acceptance criteria and the CI run; that comment is the evidence.
