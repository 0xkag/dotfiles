# vim: et sw=4 ts=4:

"""
{{ cookiecutter.__cli_command }} command line interface.
"""

from typing import (
    Any,
)

import click
import structlog

from {{ cookiecutter.package_path }} import (
    __version__,
)
from {{ cookiecutter.package_path }}.errors import (
    AppError,
)
from {{ cookiecutter.package_path }}.log import (
    LOG_FORMATS,
    LOG_LEVELS,
    logging_configure,
)

CONTEXT_SETTINGS: dict[str, Any] = {
    'auto_envvar_prefix': '{{ cookiecutter.__env_prefix }}',
    'help_option_names': ['-h', '--help'],
}

@click.{{ cookiecutter.cli_style }}(context_settings=CONTEXT_SETTINGS)
@click.option(
    '--log-format',
    default='console',
    show_default=True,
    type=click.Choice(LOG_FORMATS, case_sensitive=False),
    help='Log output format.',
)
@click.option(
    '--log-level',
    default='info',
    show_default=True,
    type=click.Choice(LOG_LEVELS, case_sensitive=False),
    help='Minimum log level.',
)
@click.option(
    '-v',
    '--verbose',
    is_flag=True,
    help='Shortcut for --log-level debug.',
)
@click.version_option(__version__)
def main(log_format: str, log_level: str, verbose: bool) -> None:
    """
    {{ cookiecutter.description }}
    """

    effective_level = 'debug' if verbose else log_level
    logging_configure(effective_level, log_format)
{%- if cookiecutter.cli_style == 'group' %}

@main.command()
def run() -> None:
    """
    Run the main task.
    """
{%- endif %}

    log = structlog.get_logger(__name__)

    try:
        log.info('starting', version=__version__)
    except AppError as exc:
        log.error('failed', error=str(exc))
        raise SystemExit(1) from exc
