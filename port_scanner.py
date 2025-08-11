import socket
from common_ports import common_ports

def get_open_ports(target, port_range, verbose=False):
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        if target.count('.') == 3 and all(part.isdigit() for part in target.split('.')):
            return "Error: Invalid IP address"
        else:
            return "Error: Invalid hostname"

    open_ports = []

    for port in range(port_range[0], port_range[1] + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((ip, port))
        if result == 0:
            open_ports.append(port)
        sock.close()

    if not verbose:
        return open_ports
    else:
        lines = [f"Open ports for {target} ({ip})", "PORT     SERVICE"]
        for port in open_ports:
            service = common_ports.get(port, "unknown")
            lines.append(f"{port:<8}{service}")
        return "\n".join(lines)
