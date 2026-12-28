"""Project identity, palette access and contrast helpers shared by every builder.

To rename the project, change PROJECT_NAME and run scripts/build_themes.py. The README, the
changelog and the page title are written by hand.
"""
import json
from pathlib import Path

PROJECT_NAME = "Hamr"
PROJECT_SLUG = PROJECT_NAME.lower()
VERSION = "1.0.0"
AUTHOR = "Dreknar"
REPOSITORY = f"https://github.com/{AUTHOR}/{PROJECT_SLUG}"

ROOT = Path(__file__).resolve().parent.parent
SCALES = json.loads((ROOT / "palette" / "nine_realms_palette.json").read_text())["scales"]
VARIANTS = ("dark", "light")
MINIMUM_CONTRAST = 4.5


def get_luminance(color):
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def get_contrast(first_color, second_color):
    lighter, darker = sorted(map(get_luminance, (first_color, second_color)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def check_contrast(label, foreground, background, minimum=MINIMUM_CONTRAST):
    contrast = get_contrast(foreground, background)
    if contrast < minimum:
        raise SystemExit(f"{label}: {foreground} on {background} is {contrast:.2f}:1")
