"""
Tests for `{{ cookiecutter.package_path }}.cli` unit.
"""

import json

from click.testing import (
    CliRunner,
)

from {{ cookiecutter.package_path }} import (
    __version__,
    cli,
)

# arguments that reach the code logging the 'starting' event
RUN_ARGS: list[str] = [{% if cookiecutter.cli_style == 'group' %}'run'{% endif %}]

def test_help(cli_runner: CliRunner) -> None:
    result = cli_runner.invoke(cli.main, ['-h'])
    assert result.exit_code == 0, result.output
    assert '--log-format' in result.output

def test_version(cli_runner: CliRunner) -> None:
    result = cli_runner.invoke(cli.main, ['--version'])
    assert result.exit_code == 0, result.output
    assert __version__ in result.output

def test_main(cli_runner: CliRunner) -> None:
    result = cli_runner.invoke(cli.main, RUN_ARGS)
    assert result.exit_code == 0, result.output
    assert 'starting' in result.output

def test_verbose(cli_runner: CliRunner) -> None:
    result = cli_runner.invoke(cli.main, ['--verbose', *RUN_ARGS])
    assert result.exit_code == 0, result.output
    assert 'starting' in result.output

def test_json_log_format(cli_runner: CliRunner) -> None:
    result = cli_runner.invoke(cli.main, ['--log-format', 'json', *RUN_ARGS])
    assert result.exit_code == 0, result.output
    payload = json.loads(result.output.strip())
    assert payload['event'] == 'starting'
    assert payload['version'] == __version__
