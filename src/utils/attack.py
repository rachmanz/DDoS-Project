import ipaddress
import socket


def send_packet(target_ip, target_port, source_ip):
    """Send a single UDP packet to target_ip:target_port.

    The "spoofed" source address is simulated by placing the packed 4-byte
    source IP into the packet payload (real source-IP spoofing requires raw
    sockets). Both `target_ip` and `source_ip` must be valid IPv4 addresses;
    otherwise ValueError is raised.
    """
    target = ipaddress.IPv4Address(target_ip)
    source = ipaddress.IPv4Address(source_ip)

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        payload = source.packed  # 4-byte packed IPv4 representing the source
        sock.sendto(payload, (str(target), target_port))
    finally:
        sock.close()