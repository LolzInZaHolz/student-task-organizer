# Team playbook — five members, four sprints

**Rule for every sprint: one story per member.** Nobody owns a whole epic, and
nobody takes two stories in the same sprint. Each story is a thin vertical
slice: router + page + tests + a pull request.

Repository: <https://github.com/LolzInZaHolz/student-task-organizer>

## Roles and allocation

| Member | Name / GitHub account | Sprint 1–2 role | Sprint 3–4 role | Sprint 4 story |
| --- | --- | --- | --- | --- |
| 1 | Abdullah — `LolzInZaHolz` | Scrum Master | **Product Owner** | 1.4 Delete a course — merged (#20) |
| 2 | Nour — `nourezzelhawary2005-hue` | Developer | **Developer** | 3.4 Today highlight (#14) |
| 3 | Eyad — `Eyad079` | **Product Owner** | **Scrum Master** | 2.4 Task sorting (#13) + process evidence |
| 4 | Ahmed Ramez — `ahmedramez04` | Developer | **Developer** | 4.4 Warning type filter — merged (#21) |
| 5 | Ahmed El Gendy — `ahmedelgendy227` | CI-CD | **CI-CD** | 5.4 Release + smoke test (#16) |

### Role rotation at Sprint 3

The rubric checks that the PO and SM roles rotated at Sprint 3.

| Member | Sprint 1–2 role | Sprint 3–4 role | What changed |
| --- | --- | --- | --- |
| 1 | Scrum Master | Product Owner | Swapped SM for PO with Member 3; took the product vision, backlog and Jira board. |
| 2 | Developer | Developer | Kept delivering stories. |
| 3 | Product Owner | Scrum Master | Swapped PO for SM with Member 1; took the ceremonies, reviews and retro. |
| 4 | Developer | Developer | Kept delivering stories. |
| 5 | CI-CD | CI-CD | Kept the pipeline and release. |

Member 1 and Member 3 swapped the PO and SM roles at Sprint 3. The change is
recorded in [`sprint-goals.md`](sprint-goals.md), in the Sprint 3 commit history
and in the Jira board. Member 1 opens the demo as PO; Member 3 runs the process
segment and the retro as SM.

## Sprint 4 status

| Story | Owner | Branch / PR | Status |
| --- | --- | --- | --- |
| 1.4 Delete a course safely | Member 1 (Abdullah) | `feature/1-4-delete-course`, PR #20 | Merged |
| 3.4 Today highlight | Member 2 (Nour) | `feature/3-4-today-highlight` | Merged (PR #30) |
| 2.4 Sort tasks | Member 3 (Eyad) | `feature/2-4-task-sorting` | Merged (PR #31) |
| 4.4 Filter warnings by type | Member 4 (Ahmed Ramez) | `feature/4-4-warning-filter`, PR #21 | Merged (PR #21) |
| 5.4 Release + smoke test | Member 5 (Ahmed El Gendy) | `feature/5-4-release-smoke-test` | Merged (PR #32) |

Nour and Eyad swapped the 3.4/2.4 delivery after the Sprint 3 rotation. Nour
keeps the week-view story he built; Eyad takes task sorting with the SM process
evidence. Each member still owns one Sprint 4 story.

The copy-paste prompts for Members 2, 3, 4 and 5 are in
[`sprint-4-prompts.md`](sprint-4-prompts.md).

## One-time setup (each member)

1. Accept the collaborator invite:
   <https://github.com/LolzInZaHolz/student-task-organizer/settings/access>
   If there is no invite left, fork the repository and open a pull request from
   the fork; do not push to `dev` or `main`.
2. Install Python 3.14 and Git.
3. Clone and set up:

   ```powershell
   cd C:\Users\<your-name>\Documents
   git clone https://github.com/LolzInZaHolz/student-task-organizer.git
   cd student-task-organizer
   py -3.14 -m venv venv
   .\venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   git config user.name "Your Full Name"
   git config user.email "your-github-email@example.com"
   ```

4. Confirm the baseline is green:

   ```powershell
   pytest -q
   flake8 .
   ```

   You should see **76 passed** and coverage at **97.08%** (well above the 80% gate).

## The loop for every story

1. **Claim the issue.** Open the Sprint 4 issue on GitHub, assign yourself, and
   move it to *In progress* on the Jira board.
2. **Update `dev`:** `git switch dev` then `git pull`.
3. **Branch:** `git switch -c feature/<story>-<slug>` (for example
   `feature/2-4-task-sorting`).
4. **Read first, then change.** Read the files you own and the existing tests
   before editing. Do not touch files owned by other members.
5. **Write the failing test first.** Run `pytest -q` and watch it fail.
6. **Implement the smallest change that makes it pass.**
7. **Run the gates:** `pytest -q` and `flake8 .`.
8. **Commit in small steps:** `git add <your files>` then
   `git commit -m "feat(tasks): sort tasks by due date, effort or title"`.
9. **Push and open a PR into `dev`:** `git push -u origin <branch>`. The PR
   description must include the story number, what changed, how you tested it,
   and `Closes #<issue>`. Request one teammate as reviewer.
10. **Wait for `lint-and-test`, get the review, squash-merge, delete the
    branch.** Then `git switch dev`, `git pull`, and confirm your commit is in
    `git log --oneline`.

## Shared rules

- **Never push to `main` or `dev`.** Branch protection rejects it. Always use a
  pull request.
- **Own your files.** Sprint 4 ownership is listed in each prompt. Shared files
  (`main.py`, `models.py`, `store.py`, `conftest.py`, `.github/`, `pytest.ini`,
  `.coveragerc`, `requirements.txt`, `railway.json`) are changed only by their
  owner or with a team agreement in the issue.
- **Contract first.** The `Course` and `Task` JSON shapes in `README.md` are the
  source of truth.
- **Errors:** `404` missing, `409` conflict, `422` schema validation.
- **Dates** are ISO `YYYY-MM-DD`; effort is a number of hours.
- **One story per PR.** If you find an unrelated bug, open an issue.
- **Record AI use** in `docs/ai-log.md` in the same PR.
- **If `dev` moved:** `git fetch origin`, `git rebase origin/dev`,
  `git push --force-with-lease`.

## Deployment and release

- Railway builds the committed `Dockerfile`; the config is `railway.json`.
- The exact click-by-click steps are in [`railway-deploy.md`](railway-deploy.md).
- The public URL goes in `README.md` and the evaluation form.
- `v1.0` is the MVP tag and must not move. `v1.1` is tagged after Sprint 4.

## Demo and viva

- Ten-minute demo + five-minute Q&A: [`demo-script.md`](demo-script.md).
- Per-member viva questions and answers: [`viva-prep.md`](viva-prep.md).
- Evaluation evidence checklist: [`evaluation-checklist.md`](evaluation-checklist.md).

## When something goes wrong

| Symptom | Fix |
| ------- | --- |
| `git push` rejected on `dev`/`main` | You are on a protected branch. Create `feature/...` and open a PR. |
| CI red, local green | Check Python 3.14 and that `requirements.txt` is unchanged. Click **Details**. |
| `ModuleNotFoundError` | Activate the venv, then `pip install -r requirements.txt`. |
| Merge conflict | You edited a file you do not own. Ask the owner in the PR, or rebase and keep their version. |
| Test sees another test's data | `conftest.py` clears both stores automatically; do not add global lists. |
| Coverage below 80% | Add tests for the missed lines shown by `pytest -q`, or ask whether the line is really reachable. |
| Railway says `Application failed to respond` | Check the app listens on `0.0.0.0:$PORT` and the domain target port matches the logs. See [`railway-deploy.md`](railway-deploy.md). |
