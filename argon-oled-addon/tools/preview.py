#!/usr/bin/env python3
"""
Render every screen of the add-on to PNG files without hardware.

Uses luma's dummy device and fake system / Supervisor data, then saves each
screen scaled up (default 4x) plus one overview sheet with all screens.

    pip install pillow qrcode luma.oled
    python3 tools/preview.py                 # -> preview/
    python3 tools/preview.py --rotation 180 --scale 6 --out /tmp/oled
    python3 tools/preview.py --default-font   # look without the DejaVu font
"""

import argparse
import os
import sys
from unittest.mock import patch

ADDON_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ADDON_DIR)

from PIL import Image, ImageDraw, ImageFont  # noqa: E402
from luma.core.device import dummy  # noqa: E402
from screens import ScreenRenderer  # noqa: E402

WIDTH, HEIGHT = 128, 64
FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SCREENS = ["logo", "qr", "hastatus", "clock", "cpu", "storage", "ram", "temp", "fan", "ip", "credits"]
PIXEL_ON = (235, 245, 255)   # bluish white, like the real panel
PIXEL_OFF = (8, 8, 12)


class FakeSystemInfo:
    def get_cpu_usage(self): return 23.0
    def get_cpu_temp(self): return 48.5
    def get_memory_usage(self): return 1843.0, 8064.0, 22.9
    def get_disk_usage(self): return 18.4, 58.3, 31.6
    def get_fan_speed(self): return {'rpm': 2850, 'pwm_percent': 45, 'status': 'Running'}


class FakeSupervisorAPI:
    def get_ip_address(self): return "192.168.1.50"
    def get_ha_url(self): return "http://192.168.1.50:8123"
    def get_ha_system_status(self):
        return {'updates': 2, 'repairs': 0, 'last_backup': '2026-11-27T03:00:00+00:00', 'backup_state': 'OK'}


def load_fonts(use_default=False):
    if use_default:
        default = ImageFont.load_default()
        return {'small': default, 'medium': default, 'large': default}
    try:
        return {size: ImageFont.truetype(FONT_PATH, px) for size, px in
                (('small', 10), ('medium', 14), ('large', 20))}
    except OSError:
        default = ImageFont.load_default()
        return {'small': default, 'medium': default, 'large': default}


def load_logo():
    path = os.path.join(ADDON_DIR, "logo.png")
    if not os.path.exists(path):
        return None
    img = Image.open(path)
    img.thumbnail((WIDTH, HEIGHT), Image.Resampling.LANCZOS)
    return img


def to_panel(img, scale):
    """Turn a 1-bit frame into an enlarged RGB image that looks like the OLED"""
    mono = img.convert("1")
    out = Image.new("RGB", mono.size, PIXEL_OFF)
    out.paste(PIXEL_ON, mask=mono)
    return out.resize((WIDTH * scale, HEIGHT * scale), Image.Resampling.NEAREST)


def render_all(rotation, scale, default_font=False):
    device = dummy(width=WIDTH, height=HEIGHT, rotate=2 if rotation == 180 else 0, mode="1")
    renderer = ScreenRenderer(device, load_fonts(default_font), temp_unit="C", logo_image=load_logo())
    system_info, supervisor = FakeSystemInfo(), FakeSupervisorAPI()
    calls = {
        "logo": renderer.draw_logo,
        "qr": lambda: renderer.draw_qr(supervisor),
        "hastatus": lambda: renderer.draw_ha_status(supervisor),
        "clock": renderer.draw_clock,
        "cpu": lambda: renderer.draw_cpu(system_info),
        "storage": lambda: renderer.draw_storage(system_info),
        "ram": lambda: renderer.draw_ram(system_info),
        "temp": lambda: renderer.draw_temp(system_info),
        "fan": lambda: renderer.draw_fan(system_info),
        "ip": lambda: renderer.draw_ip(supervisor),
        "credits": lambda: renderer.draw_credits(version="1.18.0"),
    }
    frames = {}
    with patch("time.sleep"):
        for name in SCREENS:
            calls[name]()
            frames[name] = to_panel(device.image.copy(), scale)
    return frames


def overview(frames, scale, columns=3):
    pad, label_h = 4 * scale, 6 * scale
    w, h = WIDTH * scale, HEIGHT * scale
    rows = (len(frames) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * (w + pad) + pad, rows * (h + pad + label_h) + pad), (40, 40, 46))
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype(FONT_PATH, 4 * scale)
    except OSError:
        font = ImageFont.load_default()
    for i, (name, img) in enumerate(frames.items()):
        x = pad + (i % columns) * (w + pad)
        y = pad + (i // columns) * (h + pad + label_h)
        draw.text((x, y), name, fill=(200, 200, 210), font=font)
        sheet.paste(img, (x, y + label_h))
    return sheet


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", default=os.path.join(ADDON_DIR, "preview"))
    parser.add_argument("--scale", type=int, default=4)
    parser.add_argument("--rotation", type=int, choices=(0, 180), default=0)
    parser.add_argument("--default-font", action="store_true",
                        help="use PIL's built-in font, as the add-on does when DejaVu is missing")
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    frames = render_all(args.rotation, args.scale, args.default_font)
    for name, img in frames.items():
        img.save(os.path.join(args.out, f"{name}.png"))
    overview(frames, args.scale).save(os.path.join(args.out, "overview.png"))
    print(f"Wrote {len(frames)} screens and overview.png to {args.out}")


if __name__ == "__main__":
    main()
