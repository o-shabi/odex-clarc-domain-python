# Contributing

Thank you for helping improve **oclarcdo**. This project follows common practices for Python libraries on GitHub and PyPI.

## Before you start

- Read [README.md](README.md) for scope: this package is **domain-layer primitives and contracts** only.
- Check [CHANGELOG.md](CHANGELOG.md) and existing [issues](https://github.com/o-shabi/odex-clarc-domain-python/issues).
- For security-sensitive reports, use [SECURITY.md](SECURITY.md) instead of a public issue.

## Development setup

Requirements:

- [Python 3.12+](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/)

Commands:

```bash
git clone https://github.com/o-shabi/odex-clarc-domain-python.git
cd odex-clarc-domain-python
uv sync --all-groups
uv run ruff check .
uv run ruff format .
uv run mypy
uv run pytest
```

To verify the distribution layout locally:

```bash
uv build -o ./artifacts
```

## Pull requests

1. Fork the repository and create a focused branch from `main`.
2. Keep changes scoped to a single concern when possible.
3. Match existing style (ruff, strict mypy, type hints on public API).
4. Add or update **unit tests** for behavior changes; keep coverage at or above **90%**.
5. Document **breaking API** changes in `CHANGELOG.md` under **Unreleased**.
6. Open a PR using the template; CI must pass.

## API and versioning

This project uses [Semantic Versioning](https://semver.org/). Breaking changes belong in a **major** bump (or coordinated **0.x** minors per project policy).

## CI/CD (GitHub Actions)

### CI — `ci.yml`

Runs on every push and pull request to `main`: ruff, mypy, pytest with coverage gate, `uv build`, artifact upload.

### Release — `release.yml`

| Trigger | How |
|--------|-----|
| **Git tag** | Push `v1.2.3` (leading `v`, then SemVer) |
| **Manual** | Actions → Release → Run workflow → version `1.2.3` (no `v`) |

Publishing uses [PyPI trusted publishing](https://docs.pypi.org/trusted-publishers/) (OIDC). Configure a **pypi** environment on GitHub and a trusted publisher on PyPI for this repository.

Alternatively, set a repository secret **`PYPI_API_TOKEN`** and switch the publish step to `twine upload` if you prefer API tokens.

## Code of conduct

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).

## Licensing

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE).
