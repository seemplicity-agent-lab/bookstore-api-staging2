# Contributing

- Branch from `main`; one logical change per pull request.
- Commit messages follow Conventional Commits: `fix(reports): ...`, `chore(deps): ...`.
- Fill in every section of the pull request template.
- `pytest -q` must pass. New behavior comes with a test.
- Dependency changes go in `requirements.txt` (runtime) or `requirements-dev.txt` (tests and tooling), pinned to an exact version.
