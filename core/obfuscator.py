"""Obfuscation primitives shared by every payload.

Two transformations are exposed:

    * `random_var(length, prefix)` - produces fresh, syntactically-valid
      identifiers so that no two generated payloads share variable
      names.
    * `inject_junk(payload, language)` - sprinkles harmless syntax noise
      (comments, no-op statements) into a rendered payload to break
      naive signature/hash detections.

These are deliberately *not* "anti-AV" tricks - they target CTF / lab
detections only. Aggressive obfuscation belongs outside this tool.
"""

import random
import string

# Identifier alphabets. Most languages disallow leading digits, so the
# first character is restricted to letters.
_LEAD = string.ascii_letters
_TAIL = string.ascii_letters + string.digits


def random_var(length=8, prefix=""):
    """Generate a random alphanumeric identifier.

    The first character is always a letter so the result is a legal
    identifier in bash, PowerShell, Python, and most other languages.
    """
    if length < 1:
        raise ValueError("length must be >= 1")
    body = random.choice(_LEAD) + "".join(
        random.choice(_TAIL) for _ in range(length - 1)
    )
    return f"{prefix}{body}"


def random_vars(count, length=8, prefix=""):
    """Return `count` UNIQUE random identifiers."""
    seen = set()
    while len(seen) < count:
        seen.add(random_var(length, prefix))
    return list(seen)


# --- Junk-code banks --------------------------------------------------------
# Each entry is a self-contained no-op statement valid in the target
# language. They are inserted at random positions inside a payload so the
# same template never produces the same byte sequence twice.

_JUNK = {
    "bash": [
        ": # {tag}",
        "# {tag}",
        "true # {tag}",
    ],
    "powershell": [
        "# {tag}",
        "$null = '{tag}';",
    ],
    "python": [
        "# {tag}",
        "_ = '{tag}'",
    ],
    "cmd": [
        "REM {tag}",
        ":: {tag}",
    ],
}


def _random_tag(length=10):
    return "".join(random.choice(_TAIL) for _ in range(length))


def inject_junk(payload, language="bash", density=0.35):
    """Sprinkle no-op statements into `payload`.

    :param payload: rendered payload string.
    :param language: key into the junk bank ("bash", "powershell", ...).
    :param density: probability per line of inserting a junk line above it.
    :returns: obfuscated payload string.
    """
    bank = _JUNK.get(language)
    if not bank:
        # Unknown language -> return unchanged. We never want to
        # corrupt a payload by inserting bash comments into PowerShell.
        return payload

    out_lines = []
    for line in payload.splitlines() or [payload]:
        if line.strip() and random.random() < density:
            template = random.choice(bank)
            out_lines.append(template.format(tag=_random_tag()))
        out_lines.append(line)
    return "\n".join(out_lines)
