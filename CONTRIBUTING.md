# Contributing to PySparky

PySparky welcomes focused improvements to its learning material, examples, libraries, and maintenance. Read the [engineering policy](README.md) and the target repository's own instructions before proposing a change.

## Before implementation

1. Search the target repository's issues and pull requests for related work.
2. For a feature, describe the recurring problem and show the native PySpark or standard-library approach first. Explain why a reusable helper improves on it.
3. Choose one focused repository and keep the change within its scope. Do not add a mandatory dependency on another PySparky package.
4. Check the target repository's license and the provenance of any reused code or examples. Preserve applicable notices; ask maintainers to resolve unclear rights before copying or publishing the material.

## Project tracking and recovery

Maintainers use one private organization-level GitHub Project as the sole board
for planned work across every PySparky repository. Issues stay in the repository
that owns the work; maintainers with access add unique active strategic issues
to the shared project. Contributors can propose work through issues in the
owning repository without Project access. Do not create another organization,
repository, team, or local Kanban board.

For a cross-repository deliverable, use one parent issue for the shared
outcome and link the affected pull requests. Create a separate repository
issue only for work with independent value, and add it to the same project.
Do not create remote issues for every implementation step.

When a substantial issue needs persistent execution state, keep one private
`TASK.md` checklist under the shared workspace's
`.agent/tasks/github/PySparky/<repository>/<issue>/` path. The parent issue
defines outcomes; the checklist records local steps, dependencies, checkpoints,
verification, and blockers. Do not create a local board or commit temporary
execution state to product repositories. On recovery, reconcile the checklist
with the actual branch, commits, worktree, and completed verification before
continuing. Keep the parent issue open until all required repository work is
merged and post-merge checks pass.

## Pull requests

Keep pull requests small enough to review and include:

- The problem and intended behavior, including important null, type, ordering, and failure cases.
- Tests for changed behavior, using synthetic data and public APIs.
- Documentation or runnable examples for public behavior changes.
- Compatibility and dependency impact, with exact Python, Spark, and Java versions used for relevant checks.
- Action, collection, file I/O, network, model-loading, or session-creation behavior, if present.
- Migration or release implications when public APIs or package metadata change.

Follow the repository's existing tool instructions and run the relevant checks before requesting review. Report checks accurately, including any environment limits or failures. Do not disable protections or remove failing checks just to make a pull request pass.

GitHub uses the organization's default [bug report](.github/ISSUE_TEMPLATE/bug-report.yml)
and [task proposal](.github/ISSUE_TEMPLATE/task-proposal.yml) forms when a
repository has no local issue templates. The default
[pull request template](.github/PULL_REQUEST_TEMPLATE.md) is likewise used
when the target repository has no local pull request template. A repository's
local files take precedence. The
[repository-specific agent instructions template](templates/AGENTS.md) is for
maintainers to adapt and commit themselves; GitHub does not apply it
automatically. See GitHub's documentation on [default community health
files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)
and [issue form
syntax](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/syntax-for-issue-forms).

For package repos that use mise and uv, start with the [toolchain guide](docs/tooling.md). Documentation sites use the pinned Astro, Starlight, Pydocs, Griffe, and pnpm workflow described there. Review the target repository's current metadata before adopting a template; especially keep its Spark dependency policy, license, and supported versions evidence-based.

## Safe examples and reports

Use public documentation and synthetic data. Do not include credentials, private datasets, customer information, production endpoints, or confidential logs in issues, examples, notebooks, tests, or pull requests. Review dependencies and setup scripts before adding or running them.

## Review

A maintainer may ask for a narrower scope, native alternative, more evidence, or a separate design discussion. Keep the issue and pull request description current as the implementation changes. Do not claim a feature is released until a verified release is available.
