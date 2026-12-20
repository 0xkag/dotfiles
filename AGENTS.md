# dotfiles

Notes for coding agents working in this repo.  My conventions for every
project are in `_ai/AGENTS.md`.

## macOS packages

`_reqs/requirements-macos-brew.txt` lists what is installed on my Mac,
tagged by source.  Before installing, removing or listing anything with
brew or mas, read `_docs/macos-packages.md` for the list format, the sync
routine and the trust checklist.

- Run `_bin/macos-reqs-check` after any change; it must exit 0.
- Check a new package against the trust checklist, and ask me before adding
  a third-party tap.
- Never run `brew bundle cleanup` (a `y` at its prompt uninstalls everything
  unlisted) or `brew bundle dump`.
