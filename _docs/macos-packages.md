# macOS packages

`_reqs/requirements-macos-brew.txt` lists what is installed on the Mac,
tagged by where it came from: Homebrew formulae and casks as live entries,
App Store apps and manual installs as comments.  `_bin/macos-reqs-check`
checks the list against the machine in both directions.
`brew-vs-app-store.md` compares the sources themselves.

## The list

```
# vim: set noet sw=32 ts=32:

ack	# formula
alt-tab	# cask
# amazon-kindle	# mas 302584613
# floaty	# manual
```

- One entry per line: the name, one tab, then `# formula`, `# cask`,
  `# mas <id>` or `# manual`.  The `ts=32` modeline lines the tags up.
- Sorted by name, ignoring a leading `# `.
- App Store and manual entries are commented out, so anything reading names
  for brew skips them.  Some of those names are unrelated Homebrew packages
  (`onedrive` is a formula).
- Names only, no versions.
- List what was installed on request, not dependencies.  A dependency that
  Homebrew marks as installed on request (because it was installed by hand
  first) stays off the list; clear the mark with
  `brew tab --no-installed-on-request <name>`.
- Names for brew (formulae and casks), or use `_bin/strip-comments`:

  ```
  grep -v -e '^#' -e '^$' _reqs/requirements-macos-brew.txt | cut -f1
  ```

## Keeping it in sync

After installing or removing anything with brew, mas or by hand:

1. Edit the list.  Copy an existing line's format; take an App Store id from
   `mas list`.
2. Run `_bin/macos-reqs-check`.  It exits 0 only when the list and the Mac
   agree:
   - listed but not installed: `brew bundle check --no-upgrade` on a
     Brewfile generated from the list;
   - installed but not listed: formulae installed on request, casks and
     `mas list` ids missing from the list;
   - a line it cannot parse gets a warning with its line number.
3. For a manual install, look for a cask (`brew search --cask <name>`, or the
   API below) and adopt the existing app instead of reinstalling it:
   `brew install --cask --adopt <token>`.  For a cask with
   `auto_updates true`, `--adopt` skips the version comparison
   (`Library/Homebrew/cask/artifact/moved.rb`); for any other cask the
   installed version must match.  Then retag the line from `# manual` to
   `# cask` under the cask's token.
4. On a new Mac, feed the Brewfile that the awk in `macos-reqs-check`
   generates to `brew bundle install --file=-` instead of `check`.

What to avoid:

- `brew bundle cleanup`.  Without `--force` it lists what it would
  uninstall, but on a terminal it then asks to proceed, and a `y`
  uninstalls every unlisted formula and cask and resets Homebrew's trust
  store.  Its output also suggests rerunning with `--force`.
- `brew bundle dump`.  It fails on this Mac because npm package discovery
  errors, and it would also record the npm, uv, cargo and go packages that
  mise manages.
- Reading versions into the list.  `macos-reqs-check` checks presence only;
  `brew outdated --greedy` shows versions, and self-updating casks drift
  ahead of what Homebrew recorded.

## Checking a package before installing or listing it

1. Tap.  `brew tap` prints nothing: there are no third-party taps.
   `brew info --json=v2 <name>` must show `homebrew/core` or
   `homebrew/cask`; a third-party tap needs the owner's decision.
2. Index entry, from `https://formulae.brew.sh/api/formula/<name>.json` or
   `https://formulae.brew.sh/api/cask/<token>.json`:
   - `deprecated` and `disabled`, with their dates and reasons;
   - `analytics.install.365d`, summed: a low count is not a red flag in
     the official taps, but look closer;
   - `homepage` and `license`;
   - for a cask, `url` on the vendor's own domain or the project's GitHub
     releases, and `sha256` other than `no_check`.
3. After installing an app:
   - `codesign -dv --verbose=2 /Applications/<App>.app`: the first
     `Authority=` line names the expected vendor (App Store apps show
     `Apple Mac OS Application Signing`);
   - `spctl -a -vv /Applications/<App>.app`: `source=Notarized Developer ID`
     (or the App Store);
   - sandbox, for information:
     `codesign -d --entitlements - <app> | grep -A2 app-sandbox` ends in
     `[Bool] true` when sandboxed.  App Store apps always are; most casks
     are not.

The last full check, 2026-12-20: `herdr` (homebrew/core, built from source
on GitHub, about 104,000 installs a year) and `herdr-app` (homebrew/cask,
downloaded from releases.herdr.dev with a pinned sha256, notarized and
signed by Herdr, Inc.).
