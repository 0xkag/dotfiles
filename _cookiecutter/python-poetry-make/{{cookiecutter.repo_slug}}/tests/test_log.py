"""
Tests for `{{ cookiecutter.package_path }}.log` unit.
"""

import json

import pytest
import structlog

from {{ cookiecutter.package_path }}.log import (
    logging_configure,
)

def test_level_filters(capsys: pytest.CaptureFixture[str]) -> None:
    logging_configure('warning', 'json')
    log = structlog.get_logger(__name__)

    log.info('hidden')
    log.warning('shown', key='value')

    lines = capsys.readouterr().err.splitlines()
    assert [json.loads(line)['event'] for line in lines] == ['shown']
    assert json.loads(lines[0])['key'] == 'value'
