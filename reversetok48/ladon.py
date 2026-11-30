"""Local X-Ladon implementation verified against the TikTok 48.0.2 capture."""

from base64 import b64encode
from hashlib import md5

MASK64 = 0xFFFFFFFFFFFFFFFF


def _ror64(value: int, bits: int) -> int:
    bits &= 63
    return ((value >> bits) | (value << (64 - bits))) & MASK64


def _pad(data: bytes) -> bytes:
    size = 16 - len(data) % 16
    return data + bytes([size]) * size


def _schedule(random4: bytes, aid: int) -> list[int]:
    digest = md5(random4 + str(aid).encode("ascii")).hexdigest().encode("ascii")
    words = [int.from_bytes(digest[i : i + 8], "little") for i in range(0, 32, 8)]
    left, right = words[:2]
    queue = words[2:]
    keys = words.copy() + [0] * 32
    for round_number in range(34):
        value = ((_ror64(right, 8) + left) & MASK64) ^ round_number
        queue.append(value)
        value ^= _ror64(left, 61)
        keys[round_number + 1] = value
        left, right = value, queue.pop(0)
    return keys


def ladon(khronos: int, license_id: int, aid: int, random4: bytes) -> str:
    """Return X-Ladon for one timestamp and four-byte random seed."""
    if len(random4) != 4:
        raise ValueError("random4 must be exactly 4 bytes")

    output = bytearray(random4)
    payload = _pad(f"{khronos}-{license_id}-{aid}".encode())
    keys = _schedule(random4, aid)
    for offset in range(0, len(payload), 16):
        block = payload[offset : offset + 16]
        left = int.from_bytes(block[:8], "little")
        right = int.from_bytes(block[8:], "little")
        for key in keys[:34]:
            right = key ^ ((left + _ror64(right, 8)) & MASK64)
            left = right ^ _ror64(left, 61)
        output.extend(left.to_bytes(8, "little"))
        output.extend(right.to_bytes(8, "little"))
    return b64encode(output).decode("ascii")
