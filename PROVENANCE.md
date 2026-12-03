# Repository provenance and license scope

The reviewed main baseline before the Wave 0 changes was
`b99d18fab78d3a21bbf5559a7bbb9e9595479e05`. The earlier history contains
seven commits authored under the Cenz Wong GitHub identity. The Wave 0 policy,
tooling, and reusable workflow additions have separately attributed `Codex`
or `Codex Agent` topic commits, merged through GitHub PRs by the repository
maintainer. Commit identity records are evidence of history, not by themselves
an assignment record.

The 2026-12-01 maintainer instruction sets MIT as the standard for original
PySparky code and documentation, subject to preserving existing grants. This
repository's MIT scope covers its original engineering policy, contribution
guidance, tooling documentation, package templates, license-check source, and
workflow source. The root `LICENSE` states the same scope.

The organization issue forms, pull request template, and repository-specific
`AGENTS.md` starting template added for TOOL-003 were authored for this
repository from the PySparky engineering policy and independently written
acceptance requirements. GitHub's public documentation was consulted to verify
the supported paths and issue form syntax; no GitHub documentation text or
third-party template source was copied. These original files are included in
the MIT scope listed in `LICENSE` and checked by
`scripts/check_license_scope.py`.

The files `pysparky.png` and `pysparky_imresizer.jpg` were uploaded in commit
`1dd60ddbf4444d411a0ecb51242002eccd70b77b`. Git history does not record their
creation source or license. They remain outside the MIT grant until their
provenance is established. `profile/README.md` is also outside this scope
pending separate content and provenance review. These exclusions do not alter
the rights associated with those files.

The repository does not vendor third-party implementation source. The
workflow references actions by immutable commit SHA; their implementation
remains external and is not included in the MIT scope. See
[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

The repository-level `AGENTS.md` and the updates to the engineering and
contribution policies were authored from PySparky issue #11 and the owner's
one-board decision. The guidance is original policy text; no third-party
instructions or implementation code were copied.

The Astro, Starlight, Pydocs, Griffe, Pagefind, mise, uv, pnpm, and GitHub
Pages documentation standard in `docs/tooling.md` was authored from the
maintainer-approved migration handoff in `.github#10`. Upstream documentation
was consulted for supported configuration; no upstream documentation text or
implementation code was copied.
