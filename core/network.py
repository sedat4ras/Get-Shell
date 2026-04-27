"""Network helpers: resolve the LHOST that goes into payloads.

Resolution strategy:
    1. Caller passes an interface name (e.g. "tun0") and psutil is
       installed -> exact IPv4 lookup for that interface.
    2. Caller passes an interface name without psutil -> raise, with a
       helpful message. We refuse to silently fall back, because using
       the wrong IP in a CTF payload wastes your one shot at the box.
    3. Caller passes nothing -> use the "connect to a public IP" trick
       which returns the IP of the kernel's default-route interface
       without actually sending any packets.
"""

import socket


def _default_ip():
    """Return the IPv4 of the default outbound interface."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        # SOCK_DGRAM connect() does not actually send anything - it
        # just primes the routing table so getsockname() reports the
        # source IP that *would* be used.
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    finally:
        s.close()


def _ip_via_psutil(interface):
    """IPv4 of `interface` via psutil. Returns None if iface or addr missing."""
    try:
        import psutil
    except ImportError:
        return None

    addrs = psutil.net_if_addrs()
    if interface not in addrs:
        return None

    for addr in addrs[interface]:
        # AF_INET == IPv4. Compare on family.name where possible to
        # remain platform-independent (Windows uses different AF_*
        # numeric values in some psutil builds).
        fam_name = getattr(addr.family, "name", "")
        if fam_name == "AF_INET" or addr.family == socket.AF_INET:
            return addr.address
    return None


def get_ip(interface=None):
    """Resolve the outbound IPv4 to advertise in payloads.

    :param interface: optional interface name (e.g. "tun0", "eth0").
    :returns: IPv4 string.
    :raises RuntimeError: if no IP can be determined.
    """
    if interface:
        ip = _ip_via_psutil(interface)
        if ip:
            return ip
        raise RuntimeError(
            f"Could not resolve interface '{interface}'. "
            "Install psutil (`pip install psutil`), check the iface name "
            "with `ifaces`, or pass --lip explicitly."
        )

    try:
        return _default_ip()
    except OSError as exc:
        raise RuntimeError(f"Could not auto-detect IP: {exc}") from exc


def list_interfaces():
    """Return a list of (interface_name, ipv4) tuples. Empty if psutil missing."""
    try:
        import psutil
    except ImportError:
        return []

    out = []
    for iface, addrs in psutil.net_if_addrs().items():
        for addr in addrs:
            fam_name = getattr(addr.family, "name", "")
            if fam_name == "AF_INET" or addr.family == socket.AF_INET:
                out.append((iface, addr.address))
                break
    return out
