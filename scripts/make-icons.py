#!/usr/bin/env python3
"""Nearest-neighbour app icons in the Classic green, no extra dependencies."""
import struct
import zlib
from pathlib import Path

# 16x16 "S" and a slash, drawn in the classic ink.
GLYPH = [
    "0111111111111110",
    "0100000000000010",
    "0101111111110010",
    "0101000000010010",
    "0101111110010010",
    "0100000010010010",
    "0101111110010010",
    "0101000000010010",
    "0101111111110010",
    "0100000000000010",
    "0111110001111110",
    "0000010001000000",
    "0000010001000000",
    "0000011111000000",
    "0000000000000000",
    "0111111111111110",
]

INK = (0x33, 0xFF, 0x33, 255)
BG = (0, 0, 0, 255)


def png(w, h, rgba):
    raw = b"".join(b"\x00" + rgba[y * w * 4 : (y + 1) * w * 4] for y in range(h))

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")


def render(size):
    scale = size // 16
    buf = bytearray(size * size * 4)
    for y in range(size):
        for x in range(size):
            bit = GLYPH[min(15, y // scale)][min(15, x // scale)] == "1"
            px = INK if bit else BG
            i = (y * size + x) * 4
            buf[i : i + 4] = bytes(px)
    return png(size, size, buf)


out = Path("static/icons")
out.mkdir(parents=True, exist_ok=True)
for size in (192, 512):
    (out / f"icon-{size}.png").write_bytes(render(size))
print("icons written")
