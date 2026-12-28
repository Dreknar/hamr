# Hamr

<img src="images/logo.svg" alt="A wolf head cut into colored pieces, one half cold and one half warm" width="96">

A collection of dark and light themes for different apps, all in the colors of the [Nine Realms](https://github.com/Dreknar/nine-realms) palette. Deep blue leads, backed by cold iron, tarnished gold and dried blood.

In Norse belief, the *hamr* is the outer shape of a person. Those who could change it took on the skin of a wolf or the feathers of a falcon and stayed themselves underneath. Here the apps change their skin, and the palette stays the same. The logo is a wolf halfway through that change: one side cold, one side warm.

The collection starts with three apps:

| App | What you get | Install |
|---|---|---|
| [Zed](#zed) | `Hamr Dark` and `Hamr Light` | Copy one file |
| [Slack](slack/README.md) | A dark and a light theme | Paste four colors |
| [Discord](discord/README.md) | Three gradients, each dark and light | Type in five colors, needs Nitro |

Open [`docs/index.html`](docs/index.html) in a browser for a preview with copy buttons.

## Zed

![Hamr Dark in Zed: Python file, project panel and terminal](images/zed_dark.webp)

![Hamr Light in Zed: Python file, project panel and terminal](images/zed_light.webp)

1. Copy [`zed/themes/hamr.json`](zed/themes/hamr.json) to the themes folder:
   - macOS and Linux: `~/.config/zed/themes`
   - Windows: `%APPDATA%\Zed\themes`
2. Restart Zed.
3. Run **theme selector: toggle** from the command palette and pick a theme.

To follow the system theme, add this to `settings.json`:

```json
{
  "theme": {
    "mode": "system",
    "dark": "Hamr Dark",
    "light": "Hamr Light"
  }
}
```

The syntax colors and font styles are the same as in [Valravn](https://github.com/Dreknar/valravn) for VS Code. A theme in Zed can only color what the editor tells apart, so a few things differ:

- `1` and `1.0` share one color. Strings, `True` and `None` still look different.
- `UPPER_CASE` names stand out in Python, but not in shell scripts.
- SQL, Dockerfile and CSV need their own Zed extensions for highlighting.

## Slack

![Drawing of Slack with the dark theme](images/slack_dark.webp)

```text
#0d141d,#456f9c,#92b99b,#9f514e
```

The light theme and the steps are in [`slack/README.md`](slack/README.md).

## Discord

![Drawing of Discord with the Niflheim Dark gradient](images/discord_niflheim_dark.webp)

Niflheim is blue, Muspelheim burns down to rust and gold, and Vanaheim grows into green. The colors, the direction and the intensity are in [`discord/README.md`](discord/README.md).

## Development

The theme files, `zed/extension.toml` and the two guides are generated. Edit the palette steps in `scripts/`, then build with Python 3.10 or newer:

```sh
python3 scripts/build_themes.py
```

| Path | Contents |
|---|---|
| `scripts/zed_styles.py` | Interface colors and syntax styles for Zed |
| `scripts/chat_themes.py` | Slack colors and Discord gradients |
| `scripts/project.py` | Project name, version and shared helpers |
| `palette/nine_realms_palette.json` | The Nine Realms palette, version 1.1.0 |
| `zed/` | A complete Zed extension |
| `slack/`, `discord/` | Theme values and guides |
| `docs/` | Presentation |

To add an app, keep its colors in `scripts/` as palette steps, write its files from `scripts/build_themes.py` into a folder named after the app, and add a row to the table at the top.

The build stops when text falls below a contrast of 4.5:1.

## License

[MIT](LICENSE). The Maple Mono font in `docs/fonts` has its own [license](docs/fonts/LICENSE.txt).

This is an unofficial fan project inspired by Norse mythology and the Warhammer 40,000 universe. It is not affiliated with or endorsed by Games Workshop, Zed Industries, Slack or Discord.
