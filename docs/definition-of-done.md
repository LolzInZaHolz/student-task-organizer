# Definition of Done

A story is **Done** only when every item below is true. The team agreed this
list in Sprint 1 and applies it to every story in every sprint.

## Code

- [ ] The behaviour in the story's Given-When-Then criteria is implemented.
- [ ] The code is on a feature branch named `feature/<story>-<slug>` and reaches
      `dev` through a pull request.
- [ ] At least one teammate has reviewed the pull request and the
      `lint-and-test` check is green.
- [ ] `flake8 .` passes with no warnings.
- [ ] No secrets, local paths or virtual environments are committed.

## Tests

- [ ] New behaviour has automated tests that fail before the change and pass
      after it (red → green → refactor).
- [ ] The happy path, at least one validation error and one not-found case are
      covered where they apply.
- [ ] The story's Gherkin scenario passes as part of `pytest`.
- [ ] Total application coverage stays at or above **80%** (`pytest` enforces
      this through `--cov-fail-under=80`).

## User interface

- [ ] The page for the story works against the live API, not mocked data.
- [ ] Empty, loading and error states are visible to the user.
- [ ] The page is reachable from the shared navigation.

## Documentation and process

- [ ] The README or API contract is updated if the interface changed.
- [ ] The Jira story is moved to **Done** with its acceptance criteria ticked.
- [ ] The pull request description links the story and lists the test command.
- [ ] Any AI assistance is recorded in `docs/ai-log.md`.

## Release

- [ ] The Docker image builds (`docker build`) and the container serves
      `/api/health` before the change is deployed.
- [ ] The change is deployed to the Railway URL and smoke-tested there.
- [ ] The version in `main.py` is bumped when the release is cut.
- [ ] `v1.0` is tagged only when all four epics pass this checklist on the
      deployed app.
- [ ] `v1.1` is tagged after the Sprint 4 stories pass this checklist; a
      published tag is never moved.
