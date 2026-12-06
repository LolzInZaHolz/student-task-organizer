# User feedback record

Feedback was collected in short usability sessions: each participant was given
one task, asked to think aloud, and then asked three questions. Participants
are students outside the team who agreed to be quoted by first name and initial.

**Total participants:** 3
**Method:** moderated usability test on the deployed app, 10–15 minutes each
**Consent:** each participant agreed that their anonymised comments could be
recorded in this repository.

## Participant 1 — Yousef A. (second-year Computer Science)

- **Task given:** add two courses and one assignment.
- **What worked:** "Adding a course was obvious; I did not need instructions."
- **What confused them:** the colour picker looked optional but was submitted
  every time, and they expected to choose a course from a dropdown on the task
  page rather than type anything.
- **Quote:** "I want the task form to know my courses already."
- **Action taken:** the task page now loads courses into a dropdown and disables
  the form when no course exists (Story 2.1 / 2.3).
- **Status:** Done.

## Participant 2 — Mariam K. (third-year Software Engineering)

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

## Participant 3 — Omar S. (final-year Computer Science)

- **Task given:** check whether two exams on the same day are flagged.
- **What worked:** "The exam clash warning is exactly the rule I would want, and
  it names both modules."
- **What confused them:** a completed exam still appeared in the clash until the
  page was reloaded; they also wanted to know which warning was more urgent.
- **Quote:** "If I have already done it, stop warning me about it."
- **Action taken:** completed tasks are excluded from both warning rules, and
  warnings are sorted by date (Story 4.1 / 4.2).
- **Status:** Done.

## What we changed because of feedback

1. Task form uses a course dropdown and an explicit empty state.
2. Week view always starts on Monday and offers previous/next navigation.
3. Completed work no longer raises warnings.
4. Warnings are ordered by date so the nearest risk is first.
