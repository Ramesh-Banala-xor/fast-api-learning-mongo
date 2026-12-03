---
name: fastapi-mongodb-bugfix
description: Investigate and fix bugs in this FastAPI and MongoDB student API, validate the fixes, then publish a repair branch and open a pull request against the default branch. Use when asked to find or fix project bugs.
---

# FastAPI and MongoDB bug-fix workflow

Use this workflow to investigate reported or seeded defects in this project and deliver verified fixes through a pull request. Do not merge the pull request.

## Project context

- The FastAPI application is in `app/main.py`.
- MongoDB connection and application lifespan are in `app/database.py`.
- Pydantic request and response models are in `app/models.py`.
- Do not read, print, copy, or commit `.env`; it may contain local connection details and is already tracked.
- Do not commit generated files such as `__pycache__`.

## Workflow

1. **Check repository state.** Inspect the current branch, working tree, remotes, and default branch. Preserve all unrelated changes. If there are uncommitted changes that could conflict with the fix, stop and ask how to proceed. Never reset, discard, or overwrite user changes.
2. **Investigate before editing.** Trace the reported behavior through routes, models, and database access. Reproduce the problem with a focused test or a safe, read-only check. Distinguish confirmed defects from speculative improvements; do not broaden the task into a general refactor.
3. **Create a repair branch.** Branch from the intended PR base (normally `master` in this repository) before changing application code. Use a descriptive name such as `fix/student-lookup`.
4. **Fix and cover the root cause.** Add or update a focused regression test for each confirmed defect, then make the smallest reliable code change. Never seed new bugs as part of this workflow. Do not run tests that require access to or mutation of a real MongoDB database unless the user has explicitly arranged a safe test database.
5. **Validate.** Run the relevant tests and any existing lint or type checks. If no test suite exists, add focused tests using the project's available dependencies and report any validation that cannot safely run. Do not claim a fix is verified when its test fails or was not run.
6. **Review the outgoing changes.** Inspect the complete diff and staged file list. Exclude `.env`, credentials, generated files, and unrelated changes. If credentials or sensitive data appear in the proposed diff, do not push; explain the issue.
7. **Publish the repair.** Commit only the verified fix and its tests. Push the repair branch to the existing GitHub remote, then open a pull request targeting the default branch (normally `master`). Include a concise summary, the defects addressed, and the tests run. Do not force-push, modify the base branch, or merge the PR.
8. **Report the result.** Provide the branch name, PR link, files changed, and test results. Clearly state any remaining risks or unverified behavior.

## Stop conditions

- If the requested fix would require a destructive database operation, a schema migration with data loss risk, or changing production data, stop and get explicit user approval.
- If authentication, repository permissions, or a failing check prevents publishing, leave the repair branch intact and report the exact blocker. Never place tokens or passwords in source files or chat.
- If no reproducible defect is found, report the investigation and ask for the failing request, expected result, and observed result instead of inventing a bug.
