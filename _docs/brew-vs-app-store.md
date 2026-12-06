# Homebrew vs Mac App Store

How Homebrew formulae, Homebrew casks and the Mac App Store compare as ways
to install software on macOS.  `mas` is a command line front end for the
App Store (the homebrew/core formula `mas`); apps installed through it are
ordinary App Store apps, so the App Store column covers them too.  The
package list that uses these sources is `_reqs/requirements-macos-brew.txt`.

Checked 2026-12-06 on macOS 26 with Homebrew 7.0.19 and the `mas` 7.0.0
README.

Source tags:

- `[run]` checked with a command on this Mac
- `[brew]` `brew <command> --help` or the formulae.brew.sh API
- `[brew-docs]` docs.brew.sh pages listed under Sources
- `[apple]` Apple's App Review Guidelines (introduction and 2.4.5)
- `[mas]` the `mas` README
- `[unverified]` general knowledge, not checked against a source; Apple's
  App Sandbox pages render client side and could not be fetched to confirm

## Comparison

| | Homebrew formula | Homebrew cask | Mac App Store (also via `mas`) |
|---|---|---|---|
| What it installs | CLI tools and libraries as prebuilt bottles [brew-docs] | The vendor's own `.app`, `.pkg` or binary [brew] | Apps packaged with Xcode; "no third-party installers allowed" [apple] |
| Who builds it | BrewTestBot builds bottles when a pull request is opened, and uploads them once a maintainer approves [brew-docs] | The vendor | The vendor |
| Who reviews it | Homebrew maintainers; "only Homebrew maintainers have push access to the main repositories" [brew-docs] | Homebrew maintainers; casks "must pass Homebrew's Gatekeeper checks" [brew-docs] | Apple; "every app is reviewed by experts" [apple] |
| Signed by | Ad hoc only (`Signature=adhoc` on `jq`) [run] | The vendor's Developer ID, notarized (all 14 casks here) [run] | Apple itself ("Apple Mac OS Application Signing") [run] |
| Download checksum | sha256 per bottle in the formula [brew] | sha256 in the cask, except `sha256 :no_check` casks (2780 of 7883, `spotify` among them) [brew] | Apple's signature |
| Sandboxed | No | Only if the vendor's build opts in: Windows App does, iTerm2 and Obsidian do not [run] | Always; apps "must be appropriately sandboxed" [apple] [run] |
| Reads `~/.ssh` or `~/.aws` without a prompt | Yes; runs as you [unverified] | Yes, unless sandboxed [unverified] | No; confined to `~/Library/Containers/<bundle-id>` [unverified] |
| Gatekeeper at first launch | Not quarantined, so not checked [run] | Quarantined by "Homebrew Cask", so checked [run]; Homebrew 7 has no `--no-quarantine` [brew] | Not quarantined; installed by the App Store [run] |
| Root during install | No; `/opt/homebrew` is owned by you [run] | `.pkg` casks run the vendor installer with sudo [unverified] | Apps "may not request escalation to root privileges" [apple]; `mas get`, `install`, `update` and `uninstall` use sudo [mas] |
| How it updates | `brew upgrade`, when you run it | `auto_updates true` casks update in the app; `brew upgrade` skips them unless `--greedy`, so Homebrew's recorded version goes stale [brew]; the rest use `brew upgrade` | Only through the App Store ("other update mechanisms are not allowed") [apple]; in the background when automatic updates are on [unverified]; `mas update` forces it [mas] |
| Pin a version | `brew pin` [brew] | `brew pin --cask` [brew] | No per-app pin; the only update setting is the global `AutoUpdate` in `/Library/Preferences/com.apple.commerce` [run] |
| Roll back | Not in practice; `brew cleanup` removes old versions [brew] | Not in practice; an upgrade replaces the app [unverified] | No [unverified] |
| Reinstall from a list | `brew install` | `brew install` | `mas get <id>` for free apps, `mas install <id>` for apps already on your Apple Account; paid apps are bought in the App Store first [mas] |
| Needs | Nothing extra | Nothing extra; `.pkg` casks ask for sudo | A signed-in Apple Account; `mas` also needs sudo and Spotlight indexing [mas] |
| Removal | `brew uninstall` | `brew uninstall --zap` also deletes the support files the cask lists [brew] | Drag to Trash, which leaves the container behind [unverified]; `mas uninstall` [mas] |

## Sources

- https://developer.apple.com/app-store/review/guidelines/
- https://docs.brew.sh/Bottles
- https://docs.brew.sh/How-To-Open-a-Homebrew-Pull-Request
- https://docs.brew.sh/Acceptable-Casks
- https://github.com/mas-cli/mas
- https://formulae.brew.sh/api/cask.json
