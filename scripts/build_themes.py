"""Build the Zed, Slack and Discord themes from the Nine Realms palette.

Usage: python3 scripts/build_themes.py
"""
import json

from chat_themes import (DISCORD_ANGLE, DISCORD_INTENSITY, DISCORD_TEXT, DISCORD_THEMES,
                         SLACK_FIELDS, SLACK_THEMES)
from project import (AUTHOR, PROJECT_NAME, PROJECT_SLUG, REPOSITORY, ROOT, SCALES, VARIANTS,
                     VERSION, check_contrast)
from zed_styles import (ACCENT_HUES, ANSI_GRAYS, ANSI_HUES, ANSI_STEPS, INTERFACE_COLORS,
                        PLAYER_HUES, ROLES, STATUS_HUES, STATUS_STEPS, SYNTAX_CAPTURES,
                        SYNTAX_STYLES)

GENERATED_NOTE = "<!-- Built by scripts/build_themes.py. Edit the scripts, not this file. -->"
DISCORD_BASE_THEMES = {"dark": 1, "light": 2}


def resolve_color(reference, variant):
    """Return #rrggbbaa for a role, a palette step or a (dark, light) pair of steps."""
    if reference in ROLES:
        reference = ROLES[reference]
    if isinstance(reference, tuple):
        reference = reference[VARIANTS.index(variant)]
    step, _, alpha = reference.partition("@")
    return SCALES[step] + (alpha or "ff")


def build_interface(variant):
    style = {}
    for reference, keys in INTERFACE_COLORS:
        for key in keys.split():
            if key in style:
                raise ValueError(f"{key} is defined twice")
            style[key] = resolve_color(reference, variant)
    index = VARIANTS.index(variant)
    for prefix, steps in ANSI_STEPS.items():
        for name, hue in ANSI_HUES.items():
            style[f"terminal.ansi.{prefix}{name}"] = SCALES[f"{hue}_{steps[index]}"] + "ff"
    for name, pair in ANSI_GRAYS.items():
        style[f"terminal.ansi.{name}"] = resolve_color(pair, variant)
    for name, hue in STATUS_HUES.items():
        for suffix, steps in STATUS_STEPS.items():
            style[name + suffix] = SCALES[f"{hue}_{steps[index]}"] + "ff"
    return dict(sorted(style.items()))


def build_players(variant):
    step, alpha = (("400", "59"), ("600", "40"))[VARIANTS.index(variant)]
    players = []
    for hue in PLAYER_HUES:
        color = SCALES[f"{hue}_{step}"]
        players.append({"cursor": color + "ff", "background": color + "ff",
                        "selection": color + alpha})
    # The own selection is a solid palette step, so it stays calm behind the code
    players[0]["selection"] = resolve_color("selected", variant)
    return players


def build_syntax(variant):
    syntax = {}
    for style, captures in SYNTAX_CAPTURES.items():
        color = resolve_color(SYNTAX_STYLES[style][:2], variant)
        font_style = SYNTAX_STYLES[style][2]
        for capture in captures.split():
            if capture in syntax:
                raise ValueError(f"{capture} is defined twice")
            syntax[capture] = {
                "color": color,
                "font_style": "italic" if "italic" in font_style else "normal",
                "font_weight": 700 if "bold" in font_style else 400,
            }
    return dict(sorted(syntax.items()))


def check_zed_theme(style, label):
    backgrounds = ("editor.background", "panel.background", "elevated_surface.background")
    for background in backgrounds:
        color = style[background][:7]
        for key in ("text", "text.muted", "text.placeholder", "text.accent"):
            check_contrast(f"{label} {key} on {background}", style[key][:7], color)
        for capture, entry in style["syntax"].items():
            check_contrast(f"{label} {capture} on {background}", entry["color"][:7], color)
        for name in STATUS_HUES:
            check_contrast(f"{label} {name} on {background}", style[name][:7], color)
    for key in ("text", "text.muted"):
        for background in ("element.selected", "element.hover", "element.active"):
            check_contrast(f"{label} {key} on {background}", style[key][:7],
                           style[background][:7])
    for name in STATUS_HUES:
        check_contrast(f"{label} {name} on its fill", style[name][:7],
                       style[f"{name}.background"][:7])


def build_zed():
    themes = []
    for variant in VARIANTS:
        style = build_interface(variant)
        style["background.appearance"] = "opaque"
        style["accents"] = [
            SCALES[f"{hue}_{(300, 600)[VARIANTS.index(variant)]}"] + "ff" for hue in ACCENT_HUES]
        style["players"] = build_players(variant)
        style["syntax"] = build_syntax(variant)
        name = f"{PROJECT_NAME} {variant.title()}"
        check_zed_theme(style, name)
        themes.append({"name": name, "appearance": variant, "style": style})
    return {"$schema": "https://zed.dev/schema/themes/v0.2.0.json", "name": PROJECT_NAME,
            "author": AUTHOR, "themes": themes}


def build_zed_manifest():
    return f"""id = "{PROJECT_SLUG}-theme"
name = "{PROJECT_NAME} Theme"
description = "GrimDark dark and light themes in the colors of the Nine Realms palette."
version = "{VERSION}"
schema_version = 1
authors = ["{AUTHOR}"]
repository = "{REPOSITORY}"
"""


def get_slack_colors(variant):
    colors = [SCALES[step] for step in SLACK_THEMES[variant]]
    for index in (0, 1, 3):
        check_contrast(f"Slack {variant} white text on {SLACK_FIELDS[index]}", "#ffffff",
                       colors[index])
    # Only a dot, so 3:1 is enough
    check_contrast(f"Slack {variant} presence", colors[2], colors[0], 3)
    return colors


def build_slack_guide():
    lines = [GENERATED_NOTE, "# Slack themes", "",
             "The pictures are drawings, not screenshots of the app.", ""]
    for variant in VARIANTS:
        colors = get_slack_colors(variant)
        lines += [f"## {PROJECT_NAME} {variant.title()}", "",
                  f"![{PROJECT_NAME} {variant.title()} in Slack](../images/slack_{variant}.webp)", "",
                  f"Set the Slack color mode to **{variant.title()}**, then import:", "",
                  "```text", ",".join(colors), "```", "",
                  "| Field | Color | Palette step |", "|---|---|---|"]
        lines += [f"| {field} | `{color}` | `{step}` |" for field, color, step in
                  zip(SLACK_FIELDS, colors, SLACK_THEMES[variant])]
        lines.append("")
    lines += [
        "## Install", "",
        "1. Click your profile picture and open **Preferences**, then **Appearance**.",
        "2. Pick the color mode, **Dark** or **Light**.",
        "3. Open **Custom theme** and click **Import theme**.",
        "4. Paste the line with four colors and click **Apply**.", "",
        "You can also type the four colors into the fields one at a time.", "",
        "If the side bar stays light, turn on **Darker sidebars** in the same place. "
        "Slack picks the text colors itself, and a theme cannot change the message area.", ""]
    return "\n".join(lines)


def build_discord():
    """Return the themes in the shape of the shared client theme object of the Discord API."""
    themes = {}
    for name, (description, *steps_by_variant) in DISCORD_THEMES.items():
        for variant, steps in zip(VARIANTS, steps_by_variant):
            colors = [SCALES[step] for step in steps]
            for color in colors:
                check_contrast(f"Discord {name} {variant}", SCALES[DISCORD_TEXT[variant]], color)
            themes[f"{name.lower()}_{variant}"] = {
                "name": f"{name} {variant.title()}", "description": description,
                "steps": steps, "colors": colors, "variant": variant,
                "gradient_angle": DISCORD_ANGLE, "base_mix": DISCORD_INTENSITY[variant],
                "base_theme": DISCORD_BASE_THEMES[variant]}
    return themes


def build_discord_guide(themes):
    lines = [GENERATED_NOTE, "# Discord themes", "",
             "Custom gradients need Discord Nitro. You create them in the desktop app or in the "
             "browser, and the mobile app can only apply them. The pictures are drawings, and the "
             "app may mix the colors a little differently.", ""]
    for slug, theme in themes.items():
        if theme["variant"] == "dark":
            lines += [f"## {theme['name'].split()[0]}", "", theme["description"], ""]
        lines += [f"![{theme['name']}](../images/discord_{slug}.webp)", "",
                  f"**{theme['name']}:** appearance {theme['variant'].title()}, direction "
                  f"{theme['gradient_angle']}°, intensity {theme['base_mix']}%", "",
                  "| | Color | Palette step |", "|---|---|---|"]
        lines += [f"| {index} | `{color}` | `{step}` |" for index, (color, step) in
                  enumerate(zip(theme["colors"], theme["steps"]), 1)]
        lines.append("")
    lines += [
        "## Install", "",
        "1. Open **User Settings**, then **Appearance**, and open the custom theme editor.",
        "2. Under **Appearance**, pick the moon for a dark theme or the sun for a light one.",
        "3. Under **Colors**, add squares until there are five. Click each square and type its "
        "color, from left to right.",
        f"4. Set **Gradient Direction** to {DISCORD_ANGLE}° and **Color Intensity** to "
        f"{DISCORD_INTENSITY['dark']}%.",
        "5. Apply the theme.", "",
        "A lower intensity makes the gradient calmer. Every color was checked at full intensity, "
        "so the text stays readable on any setting.", "",
        "[`discord_themes.json`](discord_themes.json) has the same values with the field names "
        "of the Discord API (`colors`, `gradient_angle`, `base_mix`, `base_theme`).", ""]
    return "\n".join(lines)


def write_file(path, text):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
    print(f"wrote {path}")


def write_json(path, data):
    write_file(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def main():
    zed = build_zed()
    discord = build_discord()
    write_json(f"zed/themes/{PROJECT_SLUG}.json", zed)
    write_file("zed/extension.toml", build_zed_manifest())
    write_file("slack/README.md", build_slack_guide())
    for variant in VARIANTS:
        write_file(f"slack/slack_{variant}.txt", ",".join(get_slack_colors(variant)) + "\n")
    write_file("discord/README.md", build_discord_guide(discord))
    write_json("discord/discord_themes.json", {
        slug: {key: theme[key] for key in ("colors", "gradient_angle", "base_mix", "base_theme")}
        for slug, theme in discord.items()})
    page_data = {
        "slack": {variant: get_slack_colors(variant) for variant in VARIANTS},
        "slack_fields": SLACK_FIELDS, "discord": discord}
    write_file("docs/theme_data.js",
               f"const THEME_DATA = {json.dumps(page_data, indent=2, ensure_ascii=False)};\n")


if __name__ == "__main__":
    main()
