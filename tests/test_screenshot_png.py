"""Screenshot framebuffer decoding (needs Pillow only)."""

import pytest

from flipper_ble_mcp import ble_worker as w

Image = pytest.importorskip("PIL.Image")


def test_fb_to_png_maps_pages_bits_and_scales(tmp_path):
    fb = bytearray(1024)
    fb[0] = 0b00000001  # page 0, col 0, bit 0 -> pixel (0, 0)
    fb[1 * 128 + 5] = 0b10000000  # page 1, col 5, bit 7 -> pixel (5, 15)
    out = tmp_path / "s.png"
    w._fb_to_png(bytes(fb), str(out))
    img = Image.open(out)
    assert img.size == (768, 384) and img.mode == "L"
    assert img.getpixel((0, 0)) == 255
    assert img.getpixel((5 * 6, 15 * 6)) == 255
    assert img.getpixel((1 * 6, 0)) == 0
    assert sum(1 for v in img.tobytes() if v) == 2 * 36
