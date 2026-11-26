# vim: et sw=4 ts=4:

"""
Entry point for `python -m {{ cookiecutter.package_path }}`.
"""

from {{ cookiecutter.package_path }}.cli import (
    main,
)

if __name__ == '__main__':
    # Click injects CLI option values at runtime.
    # pylint: disable=no-value-for-parameter
    main(prog_name='{{ cookiecutter.__cli_command }}')
