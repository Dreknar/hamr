"""Slack and Discord themes as Nine Realms palette steps."""

# Slack reads four colors in this order and picks the text color itself. All of them work with
# white text
SLACK_FIELDS = ("System navigation", "Selected items", "Presence indication", "Notifications")
SLACK_THEMES = {
    "dark": ("niflheim_975", "fjord_600", "yggdrasil_400", "blood_600"),
    "light": ("fjord_800", "fjord_600", "yggdrasil_400", "blood_600"),
}

# Discord takes up to five colors, a direction in degrees and an intensity in percent.
# Name: description, dark colors, light colors
DISCORD_ANGLE = 225
DISCORD_INTENSITY = {"dark": 60, "light": 60}
DISCORD_THEMES = {
    "Niflheim": (
        "Fjord blue, sea green and violet. The closest one to the palette, with blue in the lead.",
        ("niflheim_950", "fjord_700", "niflheim_975", "rune_800", "kraken_700"),
        ("niflheim_50", "fjord_200", "niflheim_100", "rune_200", "kraken_200"),
    ),
    "Muspelheim": (
        "Fjord blue that burns down to rust and tarnished gold.",
        ("niflheim_950", "fjord_700", "niflheim_975", "rust_700", "brass_700"),
        ("niflheim_50", "fjord_200", "niflheim_100", "rust_200", "brass_200"),
    ),
    "Vanaheim": (
        "Fjord blue that grows into verdigris and forest green.",
        ("niflheim_950", "fjord_700", "niflheim_975", "verdigris_700", "yggdrasil_700"),
        ("niflheim_50", "fjord_200", "niflheim_100", "verdigris_200", "yggdrasil_200"),
    ),
}
# Text colors that the gradients have to carry at full intensity
DISCORD_TEXT = {"dark": "iron_100", "light": "iron_900"}
