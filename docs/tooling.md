# Maintainer toolchain

Use mise to pin maintainer tools and uv directly for Python project work. `pyproject.toml` owns package metadata; `uv.lock` records the resolved project environment; `mise.toml` owns tool versions and task shortcuts. End users can install a package with pip and do not need mise or uv.

## Verified candidate versions

| Tool | Pin | Use |
|---|---|---|
| Python | `3.11.18` | Common development interpreter; packages target Python `>=3.10` only where their compatibility is verified |
| Java | `temurin-17.0.21.1+2` | Spark development and tests; remove from non-Spark projects |
| uv | `0.13.10` | Sync, lock, run, build, and docs dependencies |
| Build backend | `uv_build>=0.13.10,<0.14` | Src-layout Python packages where the backend fits the repository |

Python 3.10.22 is the minimum candidate tested for Spark packages. The recorded Spark tests cover specific Python/Spark/Java tuples; they do not establish a full Cartesian compatibility matrix. State exact versions actually tested in each repository's docs and CI.

## Setup in a repository

Review `mise.toml` tasks and tool requests before trusting a repository config. From a Spark package repository, the explicit command below installs only the pinned project tools, even when the machine's global mise config declares additional tools:

```sh
mise trust
mise install python@3.11.18 java@temurin-17.0.21.1+2 uv@0.13.10
uv lock                 # first lock generation only; review uv.lock
mise run setup           # uv sync --locked
mise run check
mise run build
mise run docs-build
```

For a non-Spark package, omit the Java pin. Do not run `uv lock` as routine maintenance; use it for initial lock creation or a reviewed dependency change. Do not rely on shell activation or a second environment manager. uv owns `.venv` and the dependency lock.

## Native uv workflow without mise

Provide compatible Python, Java when Spark is involved, and uv by another approved tool or the host environment. The project commands are the same:

```sh
uv sync --locked
uv run --locked pytest
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy src
uv build
uv run --locked --group docs mkdocs build --strict
```

The exact available tasks depend on the repository. Educational projects and the static site may omit package-build or Spark tasks.

## Reusable package workflow

Package repositories can call `.github/workflows/python-package.yml` from the `PySparky/.github` repository. Pin the call to the full commit SHA that contains the reviewed workflow; do not use `main`, a branch, or a moving major tag. Pass `test_matrix` as a JSON array of explicit supported tuples, for example:

```json
[
  {"python": "3.10.22", "java": "temurin-17.0.21.1+2", "spark": "3.5.8"},
  {"python": "3.11.18", "java": "temurin-17.0.21.1+2", "spark": "4.0.3"}
]
```

The workflow installs each tuple in its own runner, uses mise for Python/Java/uv, runs `uv sync --locked`, and then installs the selected Spark version into that job's project environment. The lockfile remains unchanged across matrix jobs. Non-Spark projects still provide `java` and `spark` keys with empty strings. Jobs have `contents: read` and receive no publishing secrets.

The build job checks the locked project, builds wheel and sdist, and optionally runs a project-local `license_check_script` against the source files and `dist/`. Release workflows should pass that script. This validates the artifact; it does not publish it. Keep publication and trusted-publishing configuration separate until project ownership and release permissions are verified.

## Package metadata and Spark dependencies

Use `templates/pyproject.toml` as a starting point for an independently installable src-layout package, not as a drop-in file. Replace the sample project name, URLs, description, version, license, Python floor, and dependencies. Add a `LICENSE` only when rights and provenance are established.

The template leaves runtime dependencies empty. Each Spark package must explicitly choose whether PySpark is a normal dependency or is supplied by the managed runtime with an optional local-install extra. Test clean standalone installs, an environment with Spark already installed, wheel installation without extras, `spark-submit` packaging, and resolver behavior before choosing. The supported Spark floor must match APIs actually used and the tuples actually tested. Keep dev/test Spark dependencies separate from runtime metadata where the selected model allows it.

## Build backend evidence

`uv_build>=0.13.10,<0.14` built both an sdist and wheel for a temporary src-layout package. The wheel installed in a clean Python 3.10.22 environment and its import/function smoke check passed. This verifies the backend and basic layout, not a target package's discovery, license files, metadata, optional dependencies, or release artifact. Build and inspect each real package separately.
