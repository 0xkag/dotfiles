---
name: git-history-rewrites
description: My commit hygiene (one reviewable change per commit, grouped
  by session and component, fix-ups folded in, bump last) and how to rewrite
  history safely
metadata:
  node_type: memory
  type: feedback
---

Each commit is one change as I would review or revert it, with its
tests and docs. That is a judgment, not a count of features:

- **Group** one session's work on one component (a template, a config, a
  tool) into one commit, with `topic:` blocks in the body when it spans
  several areas ([[commit-message-format]]). Five new template options
  are one change, not five.
- **Split** only where the parts would be judged or reverted on their
  own: a refactor apart from the behavior change built on it, a
  dependency or tooling bump apart from a feature, unrelated subsystems
  (different `topic:` prefixes). The version bump commit, with its
  changelog, stays last.
- **Fold** fix-ups, review fixes and "correct the note" commits: propose
  folding them into the commit they fix rather than leaving follow-ups;
  I regularly ask for exactly that, and for squash and reorder
  proposals before an MR goes out.
- **Bookkeeping** files I ask to keep committed (a session TODO list)
  ride along in that turn's commit; a turn that changes only the TODO
  gets its own commit.
- **Pace:** when I say "commit as you go" (or similar, such as "commit
  each step"), commit more often than **Group** allows: one commit per
  finished step that passes its tests, not one per session. Whether to
  squash them later is my call.

## Before rewriting

- Unpushed history: fold once I agree.
- Pushed branch or MR under review: confirm first; a force-push resets
  reviewers' diffs and review bots' state.
- Someone else's MR: do not rewrite their commits; see
  [[gitlab-mr-patch-comments]].
- Record the old HEAD sha. Create a backup branch only when I ask for
  one ([[git-branching]]).

## Doing it

Interactive rebase works when no editor has to open. Write the todo list to
a file, then:

```
GIT_SEQUENCE_EDITOR="cp /abs/path/todo" GIT_EDITOR=true git rebase -i --autostash <base>
```

Use `fixup` for a fold, followed by an `exec git commit --amend -q -F
<msgfile>` line to install the merged message (per
[[commit-message-format]]). `--autostash` carries my unrelated
uncommitted files. Before reordering, check that the commits commute by
comparing `git show -U0 <c> -- <file> | grep ^@@` hunk ranges. Use `git -C`
or absolute paths; a `cd` into a subdirectory breaks later `git add` paths.

## After

- For a pure fold or reorder, `git diff <old-head> HEAD` must be empty:
  byte-for-byte the same result.
- Run the tests on the final tree, and per commit when each commit must
  stand alone.
- Push only with my go-ahead ([[act-only-when-asked]]), using
  `git push --force-with-lease=<branch>:<old-sha> origin <branch>`.

**Why:** I had review fixes folded into the feature commit they tested,
then the tests commit squashed into it ("Both are for the 304 issue"),
asked for "all changelogs into the bump commit", wanted folds whose "End
result should be byte-for-byte the same", and asked for squash or reorder
proposals in at least five sessions between Sep and Nov 2026. On
2026-11-26 an agent made 21 commits for one session's python-poetry-make
template work (one per option, plus a TODO commit each turn); I said "too
many commits. Can we condense these down?" and kept two. The same day
I added: "Make sure if I say 'commit as you go' or similar that the
agent will commit more frequently."

**How to apply:** when review fixes land, ask "fold into <sha> or a
follow-up commit?" with a recommendation. Repo memories can add limits,
e.g. a repo whose live config cannot survive checking out old commits.
