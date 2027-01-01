# apparmor

AppArmor profiles for Ubuntu 24.04+ hosts where
`kernel.apparmor_restrict_unprivileged_userns = 1` blocks unprivileged
user namespaces.

## agy

Grants `userns` to the mise-installed Antigravity CLI (`antigravity` /
`agy`) so its Linux terminal sandbox and `auto` mode work without
disabling the host-wide sysctl.  The profile uses AppArmor's `@{HOME}`
tunable; if your home directory is not under `/home/`, add its parent
directory to `@{HOMEDIRS}` in `/etc/apparmor.d/tunables/home.d/site.local`.

Install and load the profile, then verify AppArmor lists it:

    sudo install -m 0644 -o root -g root \
      ~/.dotfiles/apparmor/agy /etc/apparmor.d/agy
    sudo apparmor_parser -r /etc/apparmor.d/agy
    sudo aa-status | grep agy

Restart `agy` (and run `agy server restart` if you use a shared local
`agy server`) afterward.
