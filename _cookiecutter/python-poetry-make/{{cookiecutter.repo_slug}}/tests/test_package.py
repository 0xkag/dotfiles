"""
Tests for `{{ cookiecutter.package_path }}` package metadata and errors.
"""

from {{ cookiecutter.package_path }} import (
    __version__,
)
from {{ cookiecutter.package_path }}.errors import (
    AppError,
)

def test_version_is_non_empty() -> None:
    assert isinstance(__version__, str)
    assert __version__

def test_app_error_is_exception() -> None:
    err = AppError('boom')
    assert isinstance(err, Exception)
    assert str(err) == 'boom'
