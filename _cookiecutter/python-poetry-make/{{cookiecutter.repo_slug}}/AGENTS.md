# {{ cookiecutter.repo_slug }}

{{ cookiecutter.description }}

Python 3.12 or newer, managed with poetry and driven by make.

## Layout

* `{{ cookiecutter.__package_dir }}/` -- the `{{ cookiecutter.package_path }}` package
  * `cli.py` -- the `{{ cookiecutter.__cli_command }}` click {{ cookiecutter.cli_style }}
  * `errors.py` -- `AppError`, the base for expected failures
  * `log.py` -- structlog setup, `logging_configure()`
* `tests/` -- pytest tests; doctests in the package run too
{%- if cookiecutter.use_aws == 'y' %}
* `tests/conftest.py` -- `cli_runner`, and `aws_mock` (moto) for code that
  calls AWS
{%- else %}
* `tests/conftest.py` -- the `cli_runner` fixture
{%- endif %}

## Commands

* `make develop` -- install with the dev dependencies
* `make check` -- `make lint` then `make test`; run before every commit
* `make audit` -- pip-audit of the installed dependencies (needs network)
* `make lint` -- isort (check only), ruff (docstrings), flake8, pylint,
  bandit, and mypy
* `make format` -- sort imports with isort
* `make test` -- pytest, including doctests
* `make coverage` -- line and branch coverage report; fails below 80%
* `make test-all` -- tox across Python 3.12, 3.13, and 3.14

## Conventions

* Keep lines within 80 columns.
* Imports follow the `[tool.isort]` settings in `pyproject.toml`; fix the
  order with `make format`.
* Log through structlog: `structlog.get_logger(__name__)`, with short
  lower-case event names and key/value context.
* Raise `AppError` or a subclass for expected failures; the CLI logs it and
  exits with status 1.
* Add user-visible changes under `## [Unreleased]` in `CHANGELOG.md`.
* Bump the version with `poetry run bumpversion <part>`, which updates
  `pyproject.toml` and `__init__.py`.
