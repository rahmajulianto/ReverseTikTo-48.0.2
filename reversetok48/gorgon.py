"""Project-owned X-Gorgon implementation for TikTok 48.0.2."""

from hashlib import md5
from struct import pack

PREFIX = bytes.fromhex("8404801f0000")
KEYSTREAM = bytes.fromhex("D7E1E7E74AAD61D5478679E65DB344D547D079B7")


def _reverse_bits8(value: int) -> int:
    value = ((value & 0xF0) >> 4) | ((value & 0x0F) << 4)
    value = ((value & 0xCC) >> 2) | ((value & 0x33) << 2)
    return ((value & 0xAA) >> 1) | ((value & 0x55) << 1)


def gorgon(query: str, khronos: int, stub: bytes | None) -> str:
    """Return the lowercase 26-byte X-Gorgon value."""
    buf = bytearray(20)
    buf[:4] = md5(query.encode()).digest()[:4]
    if stub is not None:
        buf[4:8] = stub[:4]
    buf[16:20] = pack(">I", khronos & 0xFFFFFFFF)

    mixed = bytearray(value ^ KEYSTREAM[i] for i, value in enumerate(buf))
    for i in range(20):
        value = ((mixed[i] >> 4) | ((mixed[i] & 0x0F) << 4)) & 0xFF
        mixed[i] = (~(_reverse_bits8(value ^ mixed[(i + 1) % 20]) ^ 20)) & 0xFF

    return (PREFIX + mixed).hex()
