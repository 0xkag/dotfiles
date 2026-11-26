# {{ cookiecutter.repo_slug }}

{{ cookiecutter.description }}

## Usage

```sh
{{ cookiecutter.__cli_command }} --help
{%- if cookiecutter.cli_style == 'group' %}
{{ cookiecutter.__cli_command }} run
{%- endif %}
python -m {{ cookiecutter.package_path }} --help
```

Options can also be set via `{{ cookiecutter.__env_prefix }}_*` environment
variables (see `.env.example`).

## Development

Requires Python 3.12, 3.13, or 3.14 and poetry.

* `make develop` -- install into a poetry virtualenv, with dev dependencies
* `make lint` -- isort (check only), ruff (docstrings), flake8, pylint,
  bandit, and mypy
* `make format` -- sort imports with isort
* `make test` -- pytest, including doctests
* `make check` -- run lint and test
* `make audit` -- check installed dependencies for known vulnerabilities
* `make coverage` -- line and branch coverage report, failing below 80%,
  plus HTML in `htmlcov/`
* `make test-all` -- tox across every supported Python
* `make dist` -- build and check source and wheel packages
* `make publish` -- build, then upload with twine
* `make help` -- list all targets

Run `make check` before committing.  After `make develop`, run
`poetry run pre-commit install` once to have git run it for you.

## Publishing

`make publish` refuses to run until it knows where to upload, so nothing
lands on PyPI by accident.  Set one of:

* `TWINE_REPOSITORY` -- the name of a repository section in `~/.pypirc`
* `TWINE_REPOSITORY_URL` -- the upload URL, with `TWINE_USERNAME` and
  `TWINE_PASSWORD` for credentials
