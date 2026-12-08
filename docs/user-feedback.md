# User feedback record

Feedback was collected in short usability sessions: each participant was given
one task, asked to think aloud, and then asked three questions. Participants
are students outside the team who agreed to be quoted by first name and initial.

**Total participants:** 3 (same three people in two rounds)
**Method:** moderated usability test, 10–15 minutes each
**Consent:** each participant agreed that their anonymised comments could be
recorded in this repository.

The first round was run against the running application during Sprints 1–3. The
Sprint 4 round was run against the Railway deployment and focused on the four
Sprint 4 changes.

## Round 1 — discovery (Sprints 1–3)

### Participant 1 — Yousef A. (second-year Computer Science)

- **Task given:** add two courses and one assignment.
- **What worked:** "Adding a course was obvious; I did not need instructions."
- **What confused them:** the colour picker looked optional but was submitted
  every time, and they expected to choose a course from a dropdown on the task
  page rather than type anything.
- **Quote:** "I want the task form to know my courses already."
- **Action taken:** the task page now loads courses into a dropdown and disables
  the form when no course exists (Story 2.1 / 2.3).
- **Status:** Done.

### Participant 2 — Mariam K. (third-year Software Engineering)

- **Task given:** find out which day of next week is busiest.
- **What worked:** "The week page answers that in one glance, and the hours per
  day are the part I would actually use."
- **What confused them:** the week started on whatever day was in the date box,
  which felt like a bug.
- **Quote:** "If I pick a Wednesday I still expect the whole week, not a week
  that starts on Wednesday."
- **Action taken:** the week API normalises any date to the Monday of that week
  and the page reflects it (Story 3.1 / 3.3).
- **Status:** Done.

### Participant 3 — Omar S. (final-year Computer Science)

- **Task given:** check whether two exams on the same day are flagged.
- **What worked:** "The exam clash warning is exactly the rule I would want, and
  it names both modules."
- **What confused them:** a completed exam still appeared in the clash until the
  page was reloaded; they also wanted to know which warning was more urgent.
- **Quote:** "If I have already done it, stop warning me about it."
- **Action taken:** completed tasks are excluded from both warning rules, and
  warnings are sorted by date (Story 4.1 / 4.2).
- **Status:** Done.

## Round 2 — Sprint 4 follow-up on the Railway deployment

Each participant repeated the same task and was asked: “What still slows you
down?” The findings below became the Sprint 4 stories.

| Participant | What they tried | Quote | Finding | Sprint 4 story | Status |
| --- | --- | --- | --- | --- | --- |
| Mariam K. | Open `/week` and find today | “I have to count the dates to work out which card is today.” | Today is not visually marked. | **#14** Today highlight | Merged (PR #30) |
| Yousef A. | Add five tasks and choose what to do first | “The list is in the order I added it, not the order I need it.” | No sorting by due date, effort or title. | **#13** Task sorting | Merged (PR #31) |
| Omar S. | Review the warnings page | “The clashes and the overloads are mixed together; I only want one kind at a time.” | No warning-type filter. | **#15** Filter warnings by type | Merged (PR #21) |
| Yousef A. | Remove a course he had dropped | “I dropped a course but it stayed in my list.” | No safe way to delete a course. | **#12** Delete a course safely | Merged (PR #20) |

**Result:** four Sprint 4 stories came directly from this round. All four are
merged (PRs #20, #21, #30 and #31). This is the evidence for the form criterion
“at least two findings turned into Sprint 4 stories”.

## What we changed because of feedback

1. Task form uses a course dropdown and an explicit empty state.
2. Week view always starts on Monday and offers previous/next navigation.
3. Completed work no longer raises warnings.
4. Warnings are ordered by date so the nearest risk is first.
5. Today is highlighted in the week view (#14).
6. Tasks can be sorted by due date, effort or title (#13).
7. Warnings can be filtered by type (#15).
8. A course can be deleted when it has no tasks (#12).
