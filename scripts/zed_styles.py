"""Zed interface colors and syntax styles as Nine Realms palette steps.

Every color is a (dark, light) pair. A step can carry `@` and an alpha in hex.
"""

ROLES = {
    "text": ("iron_100", "black"),
    "text_muted": ("iron_200", "iron_800"),
    "text_subtle": ("iron_300", "iron_700"),
    "text_disabled": ("iron_500", "iron_400"),
    "line_number": ("iron_400", "iron_600"),
    # The canvas (editor, terminal) and the frame (panels, bars) are neighboring steps, so the
    # areas read apart without outlines
    "canvas": ("niflheim_950", "white"),
    "frame": ("niflheim_975", "niflheim_50"),
    "raised": ("niflheim_900", "fjord_50"),
    "hover": ("niflheim_900", "fjord_100"),
    "pressed": ("niflheim_800", "fjord_200"),
    "selected": ("fjord_800", "fjord_200"),
    "edge": ("niflheim_900", "niflheim_100"),
    "edge_quiet": ("niflheim_900", "niflheim_100"),
    "guide": ("niflheim_800", "niflheim_100"),
    "guide_active": ("iron_600", "iron_400"),
    "accent": ("fjord_400", "fjord_600"),
    "focus": ("rune_400", "fjord_600"),
    "transparent": ("black@00", "white@00"),
}

INTERFACE_COLORS = [
    ("frame", "background surface.background status_bar.background title_bar.background "
              "title_bar.inactive_background tab_bar.background tab.inactive_background "
              "panel.background"),
    ("canvas", "editor.background editor.gutter.background toolbar.background "
               "tab.active_background terminal.background terminal.ansi.background"),
    ("raised", "elevated_surface.background editor.subheader.background element.background "
               "element.disabled editor.highlighted_line.background panel.overlay_background"),
    ("hover", "element.hover ghost_element.hover panel.overlay_hover"),
    ("pressed", "element.active ghost_element.active"),
    ("selected", "element.selected ghost_element.selected"),
    ("transparent", "border.transparent ghost_element.background ghost_element.disabled "
                    "scrollbar.track.background scrollbar.track.border scrollbar.thumb.border"),
    ("edge", "border border.disabled pane_group.border"),
    ("edge_quiet", "border.variant"),
    ("focus", "border.focused panel.focused_border"),
    (("fjord_600", "fjord_600"), "border.selected drop_target.border"),
    ("text", "text icon editor.foreground editor.active_line_number terminal.foreground"),
    ("text_muted", "text.muted icon.muted editor.hover_line_number"),
    ("text_subtle", "text.placeholder icon.placeholder editor.code_lens.foreground"),
    ("text_disabled", "text.disabled icon.disabled"),
    ("accent", "text.accent icon.accent link_text.hover"),
    ("line_number", "editor.line_number"),
    ("guide_active", "editor.invisible editor.indent_guide_active panel.indent_guide_active "
                     "panel.indent_guide_hover"),
    ("guide", "editor.indent_guide editor.wrap_guide editor.active_wrap_guide "
              "panel.indent_guide"),
    (("niflheim_900@99", "fjord_50"), "editor.active_line.background"),
    (("fjord_600@59", "fjord_400@4d"),
     "editor.document_highlight.read_background editor.document_highlight.bracket_background "
     "drop_target.background"),
    (("kraken_500@66", "kraken_400@66"), "editor.document_highlight.write_background"),
    (("brass_600@66", "brass_300@80"), "search.match_background"),
    (("brass_700", "brass_300"), "search.active_match_background"),
    (("rust_700@80", "rust_200@99"), "editor.debugger_active_line.background"),
    (("rust_400", "rust_600"), "debugger.accent"),
    (("niflheim_500@66", "niflheim_600@4d"),
     "scrollbar.thumb.background minimap.thumb.background"),
    (("niflheim_500@99", "niflheim_600@80"),
     "scrollbar.thumb.hover_background scrollbar.thumb.active_background "
     "minimap.thumb.hover_background minimap.thumb.active_background minimap.thumb.border"),
    # Git and diffs
    (("yggdrasil_400", "yggdrasil_700"), "version_control.added"),
    (("brass_400", "brass_700"), "version_control.modified"),
    (("blood_400", "blood_700"), "version_control.deleted"),
    (("rune_300", "rune_700"), "version_control.renamed"),
    (("rust_400", "rust_600"), "version_control.conflict"),
    ("text_subtle", "version_control.ignored"),
    (("yggdrasil_600@66", "yggdrasil_300@80"), "version_control.word_added"),
    (("blood_600@66", "blood_300@80"), "version_control.word_deleted"),
    (("verdigris_800@66", "verdigris_200@66"), "version_control.conflict_marker.ours"),
    (("kraken_800@66", "kraken_200@66"), "version_control.conflict_marker.theirs"),
    (("yggdrasil_700@4d", "yggdrasil_200@66"), "editor.diff_hunk.added.background"),
    (("blood_700@4d", "blood_200@66"), "editor.diff_hunk.deleted.background"),
    (("yggdrasil_700@26", "yggdrasil_200@33"), "editor.diff_hunk.added.hollow_background"),
    (("blood_700@26", "blood_200@33"), "editor.diff_hunk.deleted.hollow_background"),
    (("yggdrasil_600", "yggdrasil_500"), "editor.diff_hunk.added.hollow_border"),
    (("blood_600", "blood_500"), "editor.diff_hunk.deleted.hollow_border"),
    # Vim and Helix mode indicators
    ("white", "vim.normal.foreground vim.insert.foreground vim.replace.foreground "
              "vim.visual.foreground vim.visual_line.foreground vim.visual_block.foreground "
              "vim.helix_normal.foreground vim.helix_select.foreground"),
    ("fjord_600", "vim.normal.background vim.helix_normal.background"),
    ("yggdrasil_600", "vim.insert.background"),
    ("blood_600", "vim.replace.background"),
    ("warp_600", "vim.visual.background vim.visual_line.background "
                 "vim.visual_block.background vim.helix_select.background"),
    (("brass_600@66", "brass_300@80"), "vim.yank.background"),
    (("blood_400", "blood_600"), "vim.helix_jump_label.foreground"),
    # Terminal
    (("white", "black"), "terminal.bright_foreground"),
    ("text_subtle", "terminal.dim_foreground"),
]

# ANSI name: hue. The normal, bright and dim colors are steps of that hue
ANSI_HUES = {"red": "blood", "green": "yggdrasil", "yellow": "brass", "blue": "fjord",
             "magenta": "warp", "cyan": "rune"}
ANSI_STEPS = {"": (400, 700), "bright_": (300, 600), "dim_": (500, 800)}
ANSI_GRAYS = {
    "black": ("niflheim_900", "black"), "bright_black": ("iron_400", "iron_700"),
    "dim_black": ("niflheim_950", "iron_800"), "white": ("iron_200", "iron_700"),
    "bright_white": ("iron_50", "iron_600"), "dim_white": ("iron_400", "iron_800"),
}

# Status: hue. Each one gets a text color, a translucent fill and a border
STATUS_HUES = {
    "conflict": "rust", "created": "yggdrasil", "deleted": "blood", "error": "blood",
    "hidden": "iron", "hint": "rune", "ignored": "iron", "info": "fjord", "modified": "brass",
    "predictive": "iron", "renamed": "rune", "success": "yggdrasil", "unreachable": "iron",
    "warning": "brass",
}
STATUS_STEPS = {"": ("400", "700"), ".background": ("950", "100"), ".border": ("700", "300")}

# The first player is the user: cursor and selection
PLAYER_HUES = ("fjord", "brass", "verdigris", "thistle", "plague", "warp", "rust", "yggdrasil")
ACCENT_HUES = ("fjord", "brass", "thistle", "verdigris", "rust", "warp")

# Style: (dark, light, font style), the same styles as in the Valravn theme for VS Code
SYNTAX_STYLES = {
    "comment": ("iron_400", "iron_600", "italic"),
    "docstring": ("bone_400", "bone_600", "italic"),
    "punctuation": ("iron_300", "iron_700", ""),
    "operator": ("rune_400", "rune_600", ""),
    "word_operator": ("rune_400", "rune_600", "bold"),
    "variable": ("iron_100", "black", ""),
    "constant": ("warp_400", "warp_600", "bold"),
    "parameter": ("bone_200", "bone_700", "italic"),
    "self": ("bone_400", "bone_600", "italic"),
    "property": ("rune_300", "rune_800", ""),
    "module": ("lichen_300", "lichen_800", ""),
    "function": ("brass_400", "brass_700", ""),
    "function_definition": ("brass_400", "brass_700", "bold"),
    "function_builtin": ("brass_400", "brass_700", "italic"),
    "type": ("verdigris_400", "verdigris_600", ""),
    "type_definition": ("verdigris_400", "verdigris_600", "bold"),
    "type_builtin": ("verdigris_400", "verdigris_600", "italic"),
    "decorator": ("amber_400", "amber_700", "italic"),
    "keyword": ("fjord_400", "fjord_600", "bold"),
    "declaration": ("kraken_400", "kraken_600", "bold"),
    "modifier": ("kraken_400", "kraken_600", "bold italic"),
    "string": ("plague_400", "plague_600", ""),
    "string_unquoted": ("plague_300", "plague_700", ""),
    "escape": ("rust_300", "rust_700", "bold"),
    "number": ("thistle_400", "thistle_600", ""),
    "float": ("rust_400", "rust_600", ""),
    "language_constant": ("yggdrasil_400", "yggdrasil_700", "bold italic"),
    "key": ("fjord_400", "fjord_600", ""),
    "tag": ("kraken_300", "kraken_700", ""),
    "attribute": ("brass_400", "brass_700", "italic"),
    "heading": ("fjord_400", "fjord_600", "bold"),
    "strong": ("iron_100", "black", "bold"),
    "emphasis": ("iron_100", "black", "italic"),
    "struck": ("iron_300", "iron_700", "italic"),
    "link": ("fjord_400", "fjord_600", ""),
    "inserted": ("yggdrasil_400", "yggdrasil_700", ""),
    "deleted": ("blood_400", "blood_700", ""),
    "changed": ("brass_400", "brass_700", ""),
    "inline_hint": ("iron_300", "iron_700", "italic"),
}

# Style: Zed captures. Zed picks the longest capture that matches from the left, so
# `type.class.call` falls back to `type.class` and then to `type`
SYNTAX_CAPTURES = {
    # keyword.directive is the shebang line of a shell script
    "comment": "comment keyword.directive",
    "docstring": "comment.doc comment.documentation string.doc",
    "punctuation": "punctuation punctuation.bracket punctuation.delimiter punctuation.markup "
                   "punctuation.embedded",
    "operator": "operator punctuation.special",
    "word_operator": "keyword.operator",
    "variable": "variable embedded primary text none",
    "constant": "constant type.enum.member variant",
    "parameter": "variable.parameter parameter function.kwargs",
    "self": "variable.special variable.builtin",
    "property": "property variable.other.member",
    "module": "namespace module label",
    "function": "function",
    "function_definition": "function.definition function.special.definition "
                           "function.method.constructor",
    "function_builtin": "function.builtin",
    "type": "type constructor enum concept",
    "type_definition": "type.definition type.class.definition type.enum.definition "
                       "type.interface.definition type.struct.definition "
                       "type.parameter.definition",
    "type_builtin": "type.builtin type.class.builtin",
    "decorator": "attribute function.decorator function.annotation",
    "keyword": "keyword punctuation.list_marker media supports import charset keyframes",
    "declaration": "keyword.definition keyword.declaration",
    "modifier": "keyword.modifier",
    "string": "string",
    "string_unquoted": "text.literal string.special",
    "escape": "string.escape string.regex string.regexp constant.character.escape",
    "number": "number constant.numeric",
    "float": "number.float float",
    "language_constant": "boolean constant.builtin",
    "key": "property.json_key",
    "tag": "tag",
    "attribute": "attribute.jsx selector selector.class selector.id selector.pseudo",
    "heading": "title markup.heading",
    "strong": "emphasis.strong",
    "emphasis": "emphasis",
    "struck": "strikethrough",
    "link": "link_text link_uri markup.link",
    "inserted": "diff.plus",
    "deleted": "diff.minus",
    "changed": "diff.delta",
    "inline_hint": "hint predictive",
}
