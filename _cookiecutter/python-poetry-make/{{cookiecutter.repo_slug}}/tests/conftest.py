"""
Shared pytest fixtures for {{ cookiecutter.package_path }}.
"""
{%- if cookiecutter.use_aws == 'y' %}

from collections.abc import (
    Iterator,
)
{%- endif %}

from click.testing import (
    CliRunner,
)
{%- if cookiecutter.use_aws == 'y' %}
import moto
{%- endif %}
import pytest

@pytest.fixture
def cli_runner() -> CliRunner:
    """
    Return a Click CLI test runner.
    """

    return CliRunner()
{%- if cookiecutter.use_aws == 'y' %}

@pytest.fixture
def aws_mock(monkeypatch: pytest.MonkeyPatch) -> Iterator[None]:
    """
    Mock AWS with moto, with fake credentials so no call can reach AWS.
    """

    monkeypatch.delenv('AWS_PROFILE', raising=False)
    monkeypatch.setenv('AWS_ACCESS_KEY_ID', 'testing')
    monkeypatch.setenv('AWS_DEFAULT_REGION', 'us-east-1')
    monkeypatch.setenv('AWS_SECRET_ACCESS_KEY', 'testing')
    monkeypatch.setenv('AWS_SESSION_TOKEN', 'testing')

    with moto.mock_aws():
        yield
{%- endif %}
