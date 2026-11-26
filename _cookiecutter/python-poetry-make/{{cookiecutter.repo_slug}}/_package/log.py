# vim: et sw=4 ts=4:

"""
Logging setup for {{ cookiecutter.package_path }}.
"""

import logging
import sys

import structlog
from structlog.types import (
    Processor,
)

LOG_FORMATS = ('console', 'json')
LOG_LEVELS = ('debug', 'info', 'warning', 'error')

def logging_configure(log_level: str, log_format: str) -> None:
    """
    Configure structlog to write structured events to stderr.
    """

    level = getattr(logging, log_level.upper())

    processors: list[Processor] = [
        structlog.processors.TimeStamper(fmt='iso', utc=True),
        structlog.processors.add_log_level,
        structlog.processors.StackInfoRenderer(),
    ]
    if log_format == 'json':
        processors.extend([
            structlog.processors.format_exc_info,
            structlog.processors.JSONRenderer(),
        ])
    else:
        processors.append(structlog.dev.ConsoleRenderer())

    structlog.configure(
        cache_logger_on_first_use=False,
        logger_factory=structlog.PrintLoggerFactory(sys.stderr),
        processors=processors,
        wrapper_class=structlog.make_filtering_bound_logger(level),
    )
