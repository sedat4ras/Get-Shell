"""Post-exploitation hints printed after each payload generation.

The list is intentionally small and high-signal. Add new tips at the
bottom; they are picked at random per generation.
"""

import random

TIPS = [
    "Run `stty raw -echo; fg` (then Enter twice) after PTY upgrade for arrow keys & tab completion.",
    "On the victim, `export TERM=xterm-256color` enables clear screen and colors.",
    "Use `python3 -c 'import pty; pty.spawn(\"/bin/bash\")'` for an interactive shell, then upgrade with stty.",
    "Set `SHELL=/bin/bash; export SHELL` if the spawned shell is /bin/sh and you want bash features.",
    "If the box has no python, try `script -qc /bin/bash /dev/null` for a quick PTY.",
    "After upgrade, `stty rows 50 cols 200` matches your terminal size (check with `stty -a` locally).",
    "Drop SSH keys to ~/.ssh/authorized_keys for a stable, non-shell channel.",
    "Use `socat file:`tty`,raw,echo=0 tcp-listen:4444` on attacker side for a fully-interactive listener.",
    "Bypass restricted shells: `bash -i`, `python3 -c 'pty.spawn(\"/bin/bash\")'`, or `vi` -> `:!bash`.",
    "Check `sudo -l` immediately - misconfigured sudoers is the #1 priv-esc win in CTFs.",
    "On Windows, `whoami /priv` reveals SeImpersonate / SeBackup tokens worth chasing.",
    "Keep a backup channel: drop an authorized_keys entry or a cron job before doing anything risky.",
]


def random_tip():
    return random.choice(TIPS)
