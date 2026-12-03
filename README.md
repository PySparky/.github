# PySparky engineering policy

PySparky is an independent open-source ecosystem with two equally important goals: help engineers build useful PySpark software and teach them to write maintainable, testable, efficient native PySpark. People should be able to benefit from the learning material without installing a PySparky package.

## Learn, build, validate

- **Learn:** publish practical guidance on PySpark style, testing, Spark execution, performance, deployment, and production engineering.
- **Build:** maintain small, focused libraries with explicit APIs and independent installation and release lifecycles.
- **Validate:** support guidance and libraries with runnable examples, meaningful tests, documented compatibility, and reproducible measurements where performance is discussed.

The ecosystem is multi-repository. Spark remains responsible for distributed scheduling, optimization, and execution. PySparky packages build on public Spark APIs and compose ordinary Python functions; they do not provide another distributed scheduler.

## Feature admission

Start with a clear native PySpark example. Before adding a helper, show a recurring problem and explain what the helper improves over the native solution. Add a package API only when the behavior is reusable, meaningful, and worth maintaining. Otherwise, publish a tested recipe.

Choose a focused destination:

| Capability | Destination |
|---|---|
| General Spark column, DataFrame, session, or schema utilities | Core |
| Validation rules and data-quality reports | Data Quality |
| Function dependency graphs and selective output construction | Pipeline |
| Spark-native vector expressions and exact search | Vector |
| Explicit model-inference adapters | AI |
| Configuration dictionary generation | Config |
| Iceberg maintenance SQL generation | Iceberg Maintenance |
| Reusable patterns, explanations, and examples | Handbook or Cookbook |

Keep packages independently installable. Do not add mandatory runtime dependencies between PySparky packages. Prefer the standard library for generic logic and native Spark expressions for Spark work. Specialized dependencies belong behind optional features when practical.

## Engineering principles

- Prefer `Column`-in/`Column`-out expressions and `DataFrame`-in/`DataFrame`-out transformations with explicit inputs.
- Compose DataFrame functions with public APIs such as `DataFrame.transform`; do not mutate Spark classes or rely on import-time setup.
- Keep transformations lazy. Make actions, collection, file writes, session creation, and external calls explicit and documented.
- Prefer Spark SQL expressions and higher-order functions. Use a UDF when native expressions cannot express the operation, and explain its serialization and execution costs.
- Let users choose caching, retries, materialization, I/O, and execution boundaries. Do not hide these choices inside transformation helpers.
- Avoid wrappers that only rename a clear built-in. Avoid global state, implicit sessions, private JVM interfaces, and orchestration features that duplicate Spark.
- Define null, empty-input, duplicate-name, ordering, type, and error behavior. Test failure paths as well as successful examples.
- State the Python, Spark, and Java versions actually tested. Do not claim a full compatibility range from a single local run.

## Review expectations

A proposed feature or behavior change should include the native alternative, the intended contract, dependency impact, and the evidence that makes it worth maintaining. Tests should use small synthetic data and deterministic outcomes. Documentation should include a runnable example, limitations, action/I/O boundaries, and performance caveats where relevant. Benchmarks must state their setup and limits; do not present local results as universal performance gains.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution and review workflow. Each repository may add focused instructions that agree with this policy.

## One project for organization work

Maintainers use one private organization-level GitHub Project as the sole board
for strategic work across library, documentation, policy, and educational
repositories. Issues stay in the repository that owns the outcome; maintainers
with access add unique active strategic issues to the shared project. The board
is private, so contributors can propose work through issues in the owning
repository without Project access. Do not create repository, team, or local
Kanban boards.

For cross-repository work, keep one parent issue with the shared outcome and
link the affected pull requests. Create a separate issue only when the work is
independently valuable, and add that issue to the same project. Intermediate
implementation steps belong in a private `TASK.md` checklist only when a
deliverable needs persistent local decomposition; they do not become a second
board or a stream of temporary remote issues. The parent issue remains the
source of required outcomes.

## Reusable contribution templates

The organization-level [bug report](.github/ISSUE_TEMPLATE/bug-report.yml) and
[task proposal](.github/ISSUE_TEMPLATE/task-proposal.yml) forms and
[pull request template](.github/PULL_REQUEST_TEMPLATE.md) are provided to
PySparky repositories that do not define their own local templates. GitHub
repositories can override those defaults with local files. The
[`templates/AGENTS.md`](templates/AGENTS.md) file is a starting point for
maintainers to adapt and commit in each repository; GitHub does not distribute
it as a default community health file.

## Maintainer tooling

Package repositories use mise for pinned development tools and native uv for Python project environments, dependency locks, tests, and builds. The starting points are in [`templates/mise.toml`](templates/mise.toml), [`templates/pyproject.toml`](templates/pyproject.toml), and [`templates/docs-site/`](templates/docs-site/); see the [toolchain guide](docs/tooling.md) before adopting them. These files are examples, not instructions to overwrite existing metadata or to choose a Spark dependency model without evidence.

## License and provenance

PySparky's standard for new code is MIT, subject to repository-specific rights and provenance review. Existing repositories and third-party sources may have different terms. Check the target repository's license, preserve notices, and record source provenance. Do not assume a new license erases existing grants or that code can move between repositories because the ecosystem has a preferred license. Resolve rights and attribution before extracting, relicensing, or redistributing existing code; settle unclear terms before publication.

The original engineering policy, contribution guide, tooling documentation,
issue and pull request forms, repository instructions template, workflows,
provenance, and license-check source in this repository are licensed under MIT;
see [LICENSE](LICENSE). The organization profile README and logo image
files are excluded pending separate provenance review. See
[PROVENANCE.md](PROVENANCE.md) and
[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

## Status and releases

Documentation and package pages must distinguish released, experimental, and planned work. A merged branch is not a release: publish a version only after its package, compatibility, documentation, and artifact checks pass. Keep libraries independently versioned; do not imply a coordinated release unless one is explicitly planned.
