#!/usr/bin/env python3
"""Validate the MIT scope and provenance records for this documentation repo."""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
LICENSED_PATHS = (
    "README.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "docs/tooling.md",
    "templates/mise.toml",
    "templates/pyproject.toml",
    "templates/AGENTS.md",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/ISSUE_TEMPLATE/bug-report.yml",
    ".github/ISSUE_TEMPLATE/task-proposal.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/python-package.yml",
    ".github/workflows/license-consistency.yml",
    "scripts/check_license_scope.py",
    "PROVENANCE.md",
    "THIRD-PARTY-NOTICES.md",
)
EXCLUDED_PATHS = (
    "profile/README.md",
    "pysparky.png",
    "pysparky_imresizer.jpg",
)


def fail(message: str) -> None:
    raise SystemExit(f"license scope check failed: {message}")


def main() -> None:
    license_text = (ROOT / "LICENSE").read_text()
    if "MIT License" not in license_text or "THE SOFTWARE IS PROVIDED" not in license_text:
        fail("LICENSE does not contain the expected MIT terms")
    if not all(f"`{path}`" in license_text for path in LICENSED_PATHS):
        fail("LICENSE must explicitly list every path covered by the MIT scope")
    if not all(f"`{path}`" in license_text for path in EXCLUDED_PATHS):
        fail("LICENSE must explicitly exclude files with unresolved provenance")

    readme = (ROOT / "README.md").read_text()
    if "licensed under MIT" not in readme or "[LICENSE](LICENSE)" not in readme:
        fail("README must state the MIT scope and link to LICENSE")

    provenance = (ROOT / "PROVENANCE.md").read_text()
    if not all(path in provenance for path in EXCLUDED_PATHS):
        fail("PROVENANCE.md must list every excluded asset path")
    if "1dd60ddbf4444d411a0ecb51242002eccd70b77b" not in provenance:
        fail("PROVENANCE.md must record the logo upload commit")

    notices = (ROOT / "THIRD-PARTY-NOTICES.md").read_text()
    if "not vendor" not in notices:
        fail("THIRD-PARTY-NOTICES.md must state whether source is vendored")

    missing = [path for path in LICENSED_PATHS if not (ROOT / path).is_file()]
    if missing:
        fail(f"MIT scope contains missing files: {', '.join(missing)}")

    print("MIT scope, README declaration, provenance, and third-party notices verified")


if __name__ == "__main__":
    main()
