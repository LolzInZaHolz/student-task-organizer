# Jira setup

The brief requires a Jira board with 15+ stories that have Given-When-Then
criteria, a goal for every sprint, and a burndown or velocity chart. This folder
contains everything needed to recreate the board in a few minutes.

## 1. Create the project

1. Create a free Jira Cloud site and a **Scrum** software project.
2. Name it `Student Task Organizer` with key `STO`.

The live board used for the evaluation is:

<https://n3ae.atlassian.net/jira/software/projects/STO/boards/1?filter=&groupBy=none>

## 2. Import the backlog

Use `docs/jira-import.csv`. It is the import-safe file with **4 epics and 20
stories** (five per sprint).

`docs/jira-export.csv` is the **live export of the board used for the
evaluation** (25 issues: 4 epics and 21 stories, all `Done`). It is the file to
show if you need to prove the board state; the import file below is only needed
to recreate the board from scratch.

1. Go to **Settings → System → External system import → CSV** (or
   **Issues → Import issues → CSV**).
2. Upload `docs/jira-import.csv`.
3. Map the columns:
   - `Work item ID` → Work item ID
   - `Work type` → Work type
   - `Summary` → Summary
   - `Description` → Description
   - `Parent` → Parent
   - `Priority` → Priority
   - `Story Points` → Story Points
4. Value mapping: `Epic → Epic`, `Story → Story`.
5. Import. The 15+ story requirement is met with room to spare.

`docs/jira-backlog.csv` is the older flat file kept for reference; it uses
`Issue Type`, `Epic Name`, `Epic Link`, `Sprint` and `Assignee` columns. Either
file works, but `jira-import.csv` preserves the epic → story hierarchy.

> **Cleanup:** the live export contains one stray, empty story named
> `Sprint 1` (`STO-25`) with no description, points or assignee. Delete it on the
> board — it is not part of the backlog.

If the import maps `Status` incorrectly, import everything as `To Do` and move
the first three sprints to `Done` by hand — that matches the repository history.

## 3. Create the sprints

Create four sprints with these names and goals (also in
`docs/sprint-goals.md`):

| Sprint | Goal |
| --- | --- |
| Sprint 1 | Walking skeleton: one end-to-end slice per epic, CI on every PR. |
| Sprint 2 | Harden and test: validation, filters, 80% coverage, five Gherkin scenarios. |
| Sprint 3 | Workload intelligence and UX: polished pages and a public deployment. |
| Sprint 4 | Release v1.0, then v1.1: Sprint 4 stories, Railway deployment, demo rehearsed, retro written. |

## 4. Board and reports

- Board columns: **To Do → In Progress → In Review → Done**.
- Enable the **Epic panel** so the four epics are visible.
- Open **Reports → Velocity** and select the four sprints; take a screenshot
  for the evaluation form.
- Open **Reports → Burndown** for the active sprint; the repository copy is
  `docs/metrics/burndown-sprint-3.svg` and the velocity chart is
  `docs/metrics/velocity.svg`.

## 5. Links for the evaluation form

- Repository: `https://github.com/LolzInZaHolz/student-task-organizer`
- Deployed app: fill in after the Railway deployment (see `README.md`)
- Jira board: copy the board URL from your Jira site
