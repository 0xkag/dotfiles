"""
Move the package into its namespace directories, prune disabled toggles, and
optionally run git init.

Cookiecutter cannot render a dotted name into nested directories, so the
package is generated as _package/ and moved here.
"""

import os
import shutil
import subprocess

CI_PROVIDER = '{{ cookiecutter.ci_provider }}'
INIT_GIT = '{{ cookiecutter.init_git }}'
PACKAGE_DIR = '{{ cookiecutter.package_path }}'.replace('.', os.sep)
USE_AWS = '{{ cookiecutter.use_aws }}'

os.renames('_package', PACKAGE_DIR)

if CI_PROVIDER != 'gitlab' and os.path.exists('.gitlab-ci.yml'):
    os.remove('.gitlab-ci.yml')

if CI_PROVIDER != 'github' and os.path.isdir('.github'):
    shutil.rmtree('.github')

if USE_AWS != 'y' and os.path.exists('tests/test_aws.py'):
    os.remove('tests/test_aws.py')

# A project generated inside an existing work tree belongs to that repo, so
# skip git init there rather than nest a second repo
if INIT_GIT == 'y':
    parent_git = subprocess.run(
        ['git', '-C', os.pardir, 'rev-parse', '--is-inside-work-tree'],
        capture_output=True,
        check=False,
    )
    if parent_git.returncode == 0:
        print('init_git: skipped, already inside a git work tree')
    else:
        subprocess.run(['git', 'init', '--quiet'], check=True)
