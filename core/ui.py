"""UI helpers with optional colorama / pyperclip support.

Every other module imports from here, so this file MUST never raise on
missing optional deps. When colorama is absent we substitute a dummy
attribute proxy that returns empty strings - the calling code is then
identical regardless of whether colour is available.
"""

# --- Colour init (graceful fallback) ----------------------------------------
try:
    from colorama import Fore, Style, init as _colorama_init
    _colorama_init(autoreset=True)
    _HAS_COLOR = True
except ImportError:
    _HAS_COLOR = False

    class _Dummy:
        """Stand-in for colorama Fore/Style when the lib is missing."""

        def __getattr__(self, _name):  # any attribute -> empty string
            return ""

    Fore = _Dummy()
    Style = _Dummy()


BANNER = r"""
   ____      _      ____  _          _ _
  / ___| ___| |_   / ___|| |__   ___| | |
 | |  _ / _ \ __|  \___ \| '_ \ / _ \ | |
 | |_| |  __/ |_    ___) | | | |  __/ | |
  \____|\___|\__|  |____/|_| |_|\___|_|_|

      The Ultimate CTF Reverse Shell Framework
"""

FOOTER = "  Want to add a payload? Drop a .py in payloads/<os>/ -> see CONTRIBUTING.md\n"


def banner():
    print(f"{Fore.RED}{Style.BRIGHT}{BANNER}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{FOOTER}{Style.RESET_ALL}")


def info(msg):
    print(f"{Fore.CYAN}[*]{Style.RESET_ALL} {msg}")


def success(msg):
    print(f"{Fore.GREEN}[+]{Style.RESET_ALL} {msg}")


def warn(msg):
    print(f"{Fore.YELLOW}[!]{Style.RESET_ALL} {msg}")


def error(msg):
    print(f"{Fore.RED}[-]{Style.RESET_ALL} {msg}")


def section(title):
    bar = "=" * (len(title) + 4)
    print(f"\n{Fore.MAGENTA}{Style.BRIGHT}{bar}\n  {title}\n{bar}{Style.RESET_ALL}")


def has_color():
    return _HAS_COLOR


def copy_to_clipboard(text):
    """Try to copy `text` to the OS clipboard. Returns True on success.

    Uses pyperclip if available; otherwise returns False so the caller
    can fall back to printing instructions for the user.
    """
    try:
        import pyperclip
        pyperclip.copy(text)
        return True
    except Exception:
        # Catch broadly: pyperclip can raise on Linux when xclip/xsel
        # isn't installed even though the import itself succeeded.
        return False
