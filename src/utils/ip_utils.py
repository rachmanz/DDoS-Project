import ipaddress
from random import randint


def generate_private_ip():
    """Generate a random IPv4 address in the private 10.0.0.0/8 range."""
    return f"10.{randint(0, 255)}.{randint(0, 255)}.{randint(1, 255)}"


def validate_ip(ip):
    """Return a normalized IPv4 address string, or raise ValueError if invalid."""
    try:
        return str(ipaddress.IPv4Address(ip))
    except ipaddress.AddressValueError:
        raise ValueError(f"Invalid IPv4 address: {ip!r}")