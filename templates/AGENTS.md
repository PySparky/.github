# Repository-specific agent instructions

Adapt this file to the repository. Remove this guidance when it is no longer a
template. Keep repository instructions consistent with the PySparky
[engineering policy](https://github.com/PySparky/.github) and the machine
owner's operating rules. This public template must not contain private machine
configuration, credentials, or personal workspace paths.

## Repository purpose and boundaries

- State what this repository owns and what belongs in another PySparky project.
- Identify its supported Python, Spark, and Java versions from tested evidence.
- Record public APIs, important compatibility constraints, and release process.

## Before changing code

1. Read the repository README, current implementation, tests, and relevant issues or pull requests.
2. Check `git status`, branch, and recent history; preserve unrelated local changes.
3. Follow the repository's existing dependency manager and lockfile. For projects using the PySparky toolchain, use mise for pinned tools and uv for the project environment.
4. Find the native PySpark or standard-library approach before adding a helper or dependency.

## Project tracking and recovery

- Use the single private organization-level GitHub Project for strategic work across all PySparky repositories. Maintainers with access add unique active issues to it. Contributors without Project access should use the owning repository's issue tracker; board access is not required to contribute. Do not create another organization, repository, team, or local Kanban board.
- Keep issues in the repository that owns the outcome and add active strategic issues to the shared project. For cross-repository work, use one parent issue and link the affected pull requests. Create another issue only for work that can be delivered independently, and add it to the same project.
- Do not create remote issues for temporary implementation steps. For substantial work, use a private `TASK.md` checklist under the shared workspace's `.agent/tasks/github/PySparky/<repository>/<issue>/` path. The parent issue owns the outcomes; the checklist owns only tactical steps, dependencies, checkpoints, validation, and blockers.
- Do not make a local board or commit temporary execution state to a product repository. Keep credentials, private datasets, machine paths, and transcripts out of the checklist.
- To recover work, read the parent issue and checklist, inspect the branch, commit, and worktree, reconcile recorded progress with the actual changes, then continue. Keep the parent issue open until all required changes are merged and post-merge checks pass.

## Engineering expectations

- Use public PySpark APIs, ordinary composable functions, explicit inputs, and predictable errors.
- Keep transformations lazy. Document actions, collection, session creation, I/O, and external calls.
- Define null, empty-input, ordering, and failure behavior for public APIs.
- Use small synthetic or public datasets in tests and examples.
- Keep documentation and compatibility claims aligned with checks that actually ran.

## License and provenance

- Preserve the repository's existing license grants and applicable notices.
- Do not remove or restrict prior grants, including valid CC0 grants.
- Use MIT for new original work only when authorship and rights are established.
- Review source history and third-party terms before copying or adapting material; record provenance.
- If ownership is unclear, use an independent specification for a clean-room implementation or hold publication until rights are clear.
- Keep `LICENSE`, README declarations, package metadata, artifacts, and release checks consistent.

## Safety and publication

- Do not use production data or perform production Spark, Iceberg, or cloud writes in tests.
- Do not expose secrets or private data in source, issues, logs, or documentation.
- Do not force-push, rewrite published history, change access or protections, or publish a release before its gates pass.
- Respect repository protection and review requirements; report blockers without bypassing them.
