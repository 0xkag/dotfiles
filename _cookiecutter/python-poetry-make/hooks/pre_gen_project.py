"""
Validate template inputs before rendering files.
"""

import re
import sys

CLI_COMMAND = '{{ cookiecutter.__cli_command }}'
CLI_NAME = '{{ cookiecutter.cli_name }}'
PACKAGE_PATH = '{{ cookiecutter.package_path }}'
REPO_SLUG = '{{ cookiecutter.repo_slug }}'

if not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._-]*', REPO_SLUG):
    sys.exit(f'invalid repo_slug: {REPO_SLUG!r}')

if not re.fullmatch(r'[a-z_][a-z0-9_]*(\.[a-z_][a-z0-9_]*)*', PACKAGE_PATH):
    sys.exit(f'invalid package_path: {PACKAGE_PATH!r}')

if not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._-]*', CLI_NAME):
    sys.exit(f'invalid cli_name: {CLI_NAME!r}')

# A dot in a bare TOML key splits it into nested tables, so the
# [tool.poetry.scripts] entry uses dashes instead
if CLI_COMMAND != CLI_NAME:
    print(f'cli_name: installing the command as {CLI_COMMAND!r}')
