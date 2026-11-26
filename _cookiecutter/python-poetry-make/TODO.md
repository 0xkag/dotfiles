# python-poetry-make TODO

Session TODO list for the python-poetry-make template, kept by the agent
and committed with each turn's changes.  `[Kyle?]` marks items waiting on
me.

## Doing

## Waiting on me

## Later

* [ ] Switch from `bumpversion` 0.6.0 (a stub for `bump2version`, last
  released 2020) to the maintained `bump-my-version`: move its config to
  `[tool.bumpversion]` in `pyproject.toml`, drop `setup.cfg`, and update
  the bump command in `AGENTS.md`

## Ideas not yet requested

* CI publish job on tags that calls `make publish` (I said not now)
* Route stdlib logging (boto3) through structlog
* CI credentials for a private `poetry_source_url`
* Newer GitHub Actions majors (`checkout`, `setup-python`)
* A self-test that renders the template and runs `make check`
* `~/.cookiecutterrc` with `default_context` for author fields
* `.claude/settings.json` allowing `make lint`, `make test`, `make check`
* Nothing loads `.env`; `.env.example` only helps with direnv or similar
* A test for `__main__.py` or the `AppError` exit path (the coverage gaps)

## Done

All in the commit that adds this file (cookiecutter: Expand
python-poetry-make starter pack):

* Renamed `include_aws` to `use_aws`
* Added `use_sh`: `sh` dependency plus pylint `generated-members=sh`
* Restored isort with the house import style, checked in `make lint`
* Moved the logging setup from `cli.py` into `log.py`, with a test
* Added `make publish`; it refuses to run without a twine repository
* Added `.pre-commit-config.yaml` running `make check`
* Added `cli_style` (command or group with a `run` subcommand)
* Added the `license` choice, `copyright_holder` and `LICENSE`
* Added `CHANGELOG.md`
* Added `init_git`, skipped inside an existing work tree
* Added moto and the `aws_mock` fixture under `use_aws`
* Added `AGENTS.md` and a `CLAUDE.md` that imports it
* Dots in `cli_name` become dashes in the installed command
* Added `make format` (isort fix mode)
* Branch coverage with `fail_under = 80`
* Added `make audit` with pip-audit, kept out of `make check`
* Docstring checks with ruff's `D` rules in `make lint`
* Pins moved to `twine = "^7.0.0"` and `structlog = "^26.1.0"`

## Decided against

* pydocstyle: deprecated and archived upstream; replaced by ruff's `D`
  rules
* `poetry.toml` with `virtualenvs.in-project = true`: my global poetry
  config sets `virtualenvs.create = false`, so poetry installs into the
  active Python and an in-project venv setting would do nothing
* pytest-env with an empty `env =`: harmless; tests pass with no warnings
* `use_sh` defaulting to `y`: I keep `n` (`use_aws` stays `y`)
