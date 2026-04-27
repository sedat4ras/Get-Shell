---
name: "Bug Report"
about: "Report a crash, wrong output, or unexpected behaviour"
title: "[BUG] <short description, e.g. '--copy crashes when xclip missing'>"
labels: ["bug"]
assignees: []
---

## Describe the Bug

A clear and concise description of what went wrong.

---

## Command Used

Paste the **exact** command you ran:

```bash
python getshell.py gen bash_tcp -i tun0 --lport 4444 --listen
```

---

## Expected Behaviour

What did you expect to happen?

---

## Actual Behaviour

What actually happened? Include the **full terminal output**, including any traceback.

```
[paste output here]
```

---

## Environment

| Field | Value |
|---|---|
| OS | e.g. Windows 11 / Kali 2025.1 / Ubuntu 24.04 |
| Python version | `python --version` |
| Get-Shell version / commit | `git rev-parse --short HEAD` |
| colorama installed? | yes / no |
| psutil installed? | yes / no |
| pyperclip installed? | yes / no |

---

## Steps to Reproduce

1. ...
2. ...
3. See error

---

## Additional Context

Screenshots, packet captures, or any other information that might help diagnose the issue.
