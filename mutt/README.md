# Mutt as Alpine

`muttrc` makes mutt 2.2 behave as much like my Alpine as mutt allows: Alpine
2.26 plus the patches on
[0xkag/alpine custom-2.26.x](https://github.com/0xkag/alpine/tree/custom-2.26.x)
(fancy, compose, tome, ...), configured by `alpine/pinerc`.  Key choices come
from that branch's `alpine/keymenu.c`.

## Files

- `muttrc`: keys and behavior, the same everywhere.
- `menu`: Alpine's Select (`;`) and Apply (`a`) menus, which `muttrc` runs.
- `~/.dotfiles/_sites/current/mutt/muttrc.local`: accounts and identity for
  this site, next to the site pinerc.  Sourced last if it exists.
- `~/.dotfiles/_sites/current/mutt/aliases`: the address book, which `t`
  adds to.  Alpine's `~/.addressbook` isn't shared.
- `~/.mutt-gmail-pass.gpg` (not tracked): the gmail app password, encrypted
  with a passphrase or to my GPG key.

## Setup

1. `dotfiles-install` links `~/.muttrc` to `muttrc`.
2. Install `aspell`, `aspell-en`, and `urlscan` (in
   `_reqs/requirements-ubuntu.txt`).
3. localhost IMAP: on first connect, answer `(a)ccept always` for its
   certificate.  This is Alpine's `/novalidate-cert`; the hostname check is
   already off for localhost.
4. gmail (reading and sending): encrypt the app password Alpine uses with a
   passphrase, without it touching the disk or shell history:

   ```sh
   read -rs p && printf %s "$p" | gpg -c --yes -o ~/.mutt-gmail-pass.gpg; \
       unset p; chmod 600 ~/.mutt-gmail-pass.gpg
   ```

   On a host with my main key, `gpg -e -r <my key>` in place of `gpg -c`
   encrypts to it instead.  Don't use `--default-recipient-self`, which
   takes whatever secret key is first.

   gpg's passphrase prompt (pinentry) needs `GPG_TTY`, which
   `_shell/shellinteractive` sets; mutt decrypts the file at startup.
   Without the file, mutt asks for the password.

## Keys

Alpine commands are case-insensitive; mutt's are not.  Only the lowercase
Alpine keys are bound, so uppercase keys keep their mutt meanings (`D`
delete-pattern, `L` list-reply, `N` toggle-new, `T` tag-pattern, ...), except
`R`, which is reply-to-all.  Since `:` is SelectCur, mutt's command line is
`Esc :`.

| Screen | Alpine keys | Notes |
|---|---|---|
| Everywhere | `n` `p` arrows, Space `+` `^V` / `-` `^Y`, `w` `^W`, `:` | next/prev (arrows scroll lines in the viewer), page, WhereIs, SelectCur |
| Index | `>` `v` `.` Enter, `<` `,` `l`, `g`, `c`, `r` `f` `s` `e` `t` `d` `u`, `%` `*` `\|` `b` `h` `j` `$`, Tab | view, folder list, goto, compose, ..., print, flag, pipe, bounce, headers, jump, sort, next new |
| Index | `;` `a` `z` `&` | Select, Apply (Alpine's menus), Zoom, unXclude |
| Index | `x` | eXpunge, after "Purge N deleted messages?" |
| Index | `/` `[` `]`, `{` `}`, `(` `)`, `^R` `^U` `^T` | fancy patch: collapse/expand thread, all threads, prev/next thread, delete/undelete/select thread |
| Viewer | `i` `<` `,` / `>` `v` `.` / `q` | index / attachments / quit (asks first) |
| Viewer | `^B` `^F` | URLs, via urlscan |
| Attachments | `<` `,` `i` / `>` `v` `.` Enter / `e` `%` `x` | exit / view / export, print, external viewer |
| Folder list | `<` `,` `i` / `>` `v` `.` Enter / `a` `d` `r` | exit / open / add, delete, rename |
| Compose | `^X` `^O` `^J` | spell check then send, postpone, attach |

## Behavior

| pinerc | mutt |
|---|---|
| `expunge-only-manually` | Closing or quitting never purges; only `x` does |
| `incoming-startup-rule=last` | Start on the last message |
| `sort-key` (Arrival) | `sort=mailbox-order` |
| `index-format` | `%Z %4C %@date@ %-25.25F (%4c) %s`, with SMARTTIME (`10:42am`, `Tue09pm`, `02Nov26`) from `index-format-hook` |
| tome patch | `+` sole recipient, `.` one of several |
| `convert-dates-to-localtime` | Index dates are local (`%[...]`) |
| `show-selected-in-boldface` | Selected messages in bold; deleting one leaves it selected |
| Colors (`force-ansi-8color`, `flip-colors`, Alpine's defaults) | White text, black on yellow status line, black on white cursor line, black on white messages and prompts; replaces Ubuntu's `/etc/Muttrc.d/colors.rc` |
| `patterns-indexcolors` (one sender's color) | In `muttrc.local` |
| `include-text-in-reply`, `forward-as-attachment` | `include=yes`, `mime_forward=yes` |
| `spell-check-before-sending` | `^X` runs aspell, then sends |
| Composer, `customized-hdrs=From:` | nvim with headers above the body |
| `viewer-overlap` | `pager_context=2`; Space stops at the end of a message |
| "Really quit Alpine?" | `quit=ask-yes` |
| `mail-check-interval=30` | `mail_check=30`, `timeout=30` |
| Delay-removal patch | `sleep_time=0` |
| `user-domain`, `alt-addresses` | `hostname`, `alternates` |
| Gmail role | Reply/forward from the address mail was sent to; compose as gmail in gmail folders; mail from gmail goes out through `smtp.gmail.com`, since Gmail rejects it from my mail server |

## Differences from Alpine

- Reply doesn't ask about reply-to-all (use `R`), and `*` only toggles
  Important.
- Select and Apply show Alpine's menus, but a criterion that needs input
  finishes in mutt's pattern prompt, pre-filled (`~s "` for Subject,
  `~d 30/12/2026` for Date, `~m ` for Number).  Text is a regular expression
  (case-insensitive unless it has capitals), Number takes one range
  (`1-10`), dates are `DD/MM/YYYY` and BEFORE includes the date typed (it
  starts at yesterday), and sizes take `K` or `M` (`~z >100K`).  There's no
  Flip, Keyword, Rule, or TakeAddr.
- Zoom doesn't toggle; `&` unzooms.
- No role prompt or `#`.  From: is in the editor's headers, and the compose
  screen's `Esc f` changes it.  Replies and forwards come from whichever
  alternate address the message went to, not just gmail.
- The compose patch's "compose to sender" is mutt's `<compose-to-sender>`,
  unbound.
- `saved-msg-name-rule=last-folder-used` has no equivalent; press Up at the
  save prompt.
- mutt 2.2 `index_format` has no percentage widths or keywords (SUBJKEY).
- Index colors color whole lines, not just a status symbol: deleted messages
  are red, and mail to me has no red `+`.  The key help line at the bottom
  shares the status line's black on yellow.
- The viewer shows the Date: header as sent, not local time.
- One folder collection: `=` is localhost `mbox/`.  For others, `g` a URL
  (`imaps://imap.gmail.com/`), then `?` to list.
- URLs open through urlscan, not inline with Enter, and not through
  `url-viewers` (`writeurl`).
- `x` leaves "Purge?" on until the next folder open, so quitting after
  deleting more messages asks.
- Holding deleted messages until `x` relies on IMAP keeping `\Deleted`; local
  mbox and maildir folders drop the marks on close.
- mutt also uses the viewer for help and attachments, so `q` asks "Quit
  Mutt?" there too.  Answering yes in one of those only goes back a level,
  and then the next `q` quits without asking.  Use `i`, `<`, or `,` to back
  out.
- `^X` and aspell spell check the body only; `y` sends without checking.
