from pathlib import Path
import re

CHAOS_PATH = Path(r"C:\Program Files\RStudio\resources\app\resources\themes\chaos.rstheme")
OUT_STANDALONE = Path(r"c:\Users\mukes\Downloads\New folder\rstudio-vespera-theme")
OUT_REPO = Path(r"c:\Users\mukes\Downloads\New folder\vscode-all-black-win11\rstudio")


def extract_xterm_256() -> str:
    """Extract standard xterm colors 16..255 from RStudio's built-in theme."""
    text = CHAOS_PATH.read_text(encoding="utf-8")
    lines = []
    for line in text.splitlines():
        m = re.match(r"^\.xterm(?:Bg)?Color(\d+)\b", line)
        if m and int(m.group(1)) >= 16:
            lines.append(line)
    return "\n".join(lines)


def build_theme(
    theme_name: str,
    fg: str,
    fg_muted: str,
    border: str,
    border_strong: str,
    surface_hover: str,
    surface_active: str,
    accent: str,
    accent_bright: str,
    accent_selection: str,
    func_gold: str,
    string_ember: str,
    type_slate: str,
    prop_limestone: str,
    num_brass: str,
    comment_col: str,
    err_col: str,
    ok_col: str,
) -> str:
    xterm_256 = extract_xterm_256()
    return f"""/* rs-theme-name: {theme_name} */
/* rs-theme-is-dark: TRUE */

/* ==========================================================================
   {theme_name} — Minimal #000000 Pitch-Black OLED Theme for RStudio
   ========================================================================== */

/* --- Ace Source Editor & R Console --- */
.ace_gutter {{
  background: #000000 !important;
  color: #4a453e !important;
  border-right: 1px solid {border} !important;
}}

.ace_gutter-active-line {{
  background-color: #090807 !important;
  color: {accent_bright} !important;
}}

.ace_gutter-cell.ace_warning {{
  background-image: none;
  background: {accent};
  border-left: none;
  padding-left: 0;
  color: #000000;
}}

.ace_gutter-cell.ace_error {{
  background-position: -6px center;
  background-image: none;
  background: {err_col};
  border-left: none;
  padding-left: 0;
  color: #000000;
}}

.ace_print-margin {{
  width: 0px;
  border-left: 1px solid {border};
  background: #000000;
}}

.ace_editor,
.ace_editor_theme .profvis-flamegraph,
.ace_editor_theme {{
  background-color: #000000 !important;
  color: {fg} !important;
}}

.ace_scroller {{
  background-color: #000000 !important;
}}

.ace_cursor {{
  border-left: 2px solid {accent_bright} !important;
}}

.ace_cursor.ace_overwrite {{
  border-left: 0px;
  border-bottom: 2px solid {accent_bright} !important;
}}

.ace_marker-layer .ace_selection {{
  background: {accent_selection} !important;
}}

.ace_editor.ace_multiselect .ace_selection.ace_start {{
  box-shadow: 0 0 3px 0px #000000;
  border-radius: 2px;
}}

.ace_marker-layer .ace_step {{
  background: #2b2313;
}}

.ace_marker-layer .ace_bracket {{
  margin: -1px 0 0 -1px;
  border: 1px solid {accent_bright} !important;
  background-color: rgba(212, 155, 56, 0.16) !important;
}}

.ace_bracket {{
  margin: 0 !important;
  border: 1px solid {accent} !important;
  background-color: rgba(212, 155, 56, 0.18) !important;
}}

.ace_marker-layer .ace_active-line {{
  background: #090807 !important;
}}

.ace_marker-layer .ace_selected-word {{
  border: 1px solid {accent}66;
  background-color: {accent}1c;
}}

.ace_invisible {{
  color: #24201b;
}}

/* --- Syntax Highlighting (R, R Markdown, Quarto, Python, C++, SQL) --- */
.ace_keyword {{
  color: {accent} !important;
}}

.ace_keyword.ace_operator {{
  color: #9e968b !important;
}}

.ace_paren.ace_keyword.ace_operator {{
  color: {accent_bright} !important;
}}

.ace_storage,
.ace_storage.ace_type {{
  color: {type_slate} !important;
}}

.ace_constant {{
  color: {accent_bright} !important;
}}

.ace_constant.ace_language {{
  color: {accent_bright} !important;
}}

.ace_constant.ace_library {{
  color: {type_slate} !important;
}}

.ace_constant.ace_numeric {{
  color: {num_brass} !important;
}}

.ace_invalid,
.ace_invalid.ace_deprecated {{
  color: #ffffff;
  background-color: {err_col};
}}

.ace_support {{
  color: {type_slate};
}}

.ace_support.ace_function,
.ace_function {{
  color: {func_gold} !important;
}}

.ace_support.ace_type,
.ace_support.ace_class {{
  color: {type_slate} !important;
}}

.ace_string {{
  color: {string_ember} !important;
}}

.ace_string.ace_regexp {{
  color: {accent_bright} !important;
}}

.ace_comment {{
  color: {comment_col} !important;
  font-style: italic;
  padding-bottom: 0px;
}}

.ace_variable,
.ace_identifier {{
  color: {fg};
}}

.ace_variable.ace_parameter {{
  color: {prop_limestone} !important;
}}

.ace_meta.ace_tag {{
  color: {accent} !important;
}}

.ace_entity.ace_other.ace_attribute-name {{
  color: {prop_limestone} !important;
}}

.ace_markup.ace_heading {{
  color: {accent_bright} !important;
  font-weight: bold;
}}

.ace_markup.ace_list {{
  color: {accent} !important;
}}

.ace_markup.ace_underline {{
  text-decoration: underline;
}}

/* --- Code Folding & Indent Guides --- */
.ace_fold-widget {{
  text-align: center;
  color: {fg_muted};
}}

.ace_fold-widget:hover {{
  color: {accent_bright};
}}

.ace_fold-widget.ace_start,
.ace_fold-widget.ace_end,
.ace_fold-widget.ace_closed {{
  background: none;
  border: none;
  box-shadow: none;
}}

.ace_fold-widget.ace_start:after {{ content: '▾'; }}
.ace_fold-widget.ace_end:after {{ content: '▴'; }}
.ace_fold-widget.ace_closed:after {{ content: '‣'; }}

.ace_indent-guide {{
  border-right: 1px solid #141210 !important;
  margin-right: -1px;
}}

.ace_fold {{
  background: {surface_active};
  border-radius: 3px;
  color: {accent_bright};
  border: 1px solid {border_strong};
}}

.ace_fold:hover {{
  background: {accent};
  color: #000000;
}}

.nocolor.ace_editor .ace_line span {{
  color: {accent} !important;
}}

/* --- R Markdown / Quarto Code Chunks & Console Output --- */
.ace_marker-layer .ace_foreign_line {{
  position: absolute;
  z-index: -1;
  background-color: #080706 !important;
}}

.ace_node-selector {{
  background-color: {accent};
}}

.ace_comment-highlight {{
  color: #000000;
  background-color: {accent_bright};
}}

.ace_marker-layer .ace_active_debug_line {{
  position: absolute;
  z-index: -1;
  background-color: #291f0c !important;
}}

.ace_marker-layer .ace_find_line {{
  position: absolute;
  z-index: -1;
  background-color: #21190b !important;
}}

.ace_console_error {{
  background-color: #170807 !important;
  color: {err_col} !important;
}}

/* --- Integrated Terminal (xterm.js) --- */
.terminal {{
  background-color: #000000 !important;
  color: {fg} !important;
  font-feature-settings: "liga" 0;
  position: relative;
  user-select: none;
  -ms-user-select: none;
  -webkit-user-select: none;
}}

.terminal .xterm-viewport,
.xterm .xterm-viewport {{
  background-color: #000000 !important;
  overflow-y: scroll;
}}

.terminal.xterm-cursor-style-block.focus:not(.xterm-cursor-blink-on) .terminal-cursor {{
  background-color: {accent_bright} !important;
  color: #000000 !important;
}}

.terminal.focus.xterm-cursor-style-bar:not(.xterm-cursor-blink-on) .terminal-cursor::before,
.terminal.focus.xterm-cursor-style-underline:not(.xterm-cursor-blink-on) .terminal-cursor::before {{
  content: '';
  position: absolute;
  background-color: {accent_bright} !important;
}}

.terminal:not(.focus) .terminal-cursor {{
  outline: 1px solid {accent_bright};
  outline-offset: -1px;
}}

.terminal .xterm-selection div {{
  position: absolute;
  background-color: {accent_selection} !important;
}}

.xtermInvertColor {{ color: #000000; }}
.xtermInvertBgColor {{ background-color: {fg}; }}
.xtermBold {{ font-weight: bold; }}
.xtermBlur {{ filter: brightness(75%); }}
.xtermUnderline {{ text-decoration: underline; }}
.xtermBlink {{ text-decoration: blink; }}
.xtermHidden {{ visibility: hidden; }}
.xtermItalic {{ font-style: italic; }}
.xtermStrike {{ text-decoration: line-through; }}

.xtermColor0 {{ color: #000000 !important; }}
.xtermBgColor0 {{ background-color: #000000; }}
.xtermColor1 {{ color: {err_col} !important; }}
.xtermBgColor1 {{ background-color: {err_col}; }}
.xtermColor2 {{ color: {ok_col} !important; }}
.xtermBgColor2 {{ background-color: {ok_col}; }}
.xtermColor3 {{ color: {accent} !important; }}
.xtermBgColor3 {{ background-color: {accent}; }}
.xtermColor4 {{ color: {type_slate} !important; }}
.xtermBgColor4 {{ background-color: {type_slate}; }}
.xtermColor5 {{ color: #a8889c !important; }}
.xtermBgColor5 {{ background-color: #a8889c; }}
.xtermColor6 {{ color: #6f9fa3 !important; }}
.xtermBgColor6 {{ background-color: #6f9fa3; }}
.xtermColor7 {{ color: {fg} !important; }}
.xtermBgColor7 {{ background-color: {fg}; }}
.xtermColor8 {{ color: {comment_col} !important; }}
.xtermBgColor8 {{ background-color: {comment_col}; }}
.xtermColor9 {{ color: #eb7b6e !important; }}
.xtermBgColor9 {{ background-color: #eb7b6e; }}
.xtermColor10 {{ color: #99c299 !important; }}
.xtermBgColor10 {{ background-color: #99c299; }}
.xtermColor11 {{ color: {accent_bright} !important; }}
.xtermBgColor11 {{ background-color: {accent_bright}; }}
.xtermColor12 {{ color: #9ab7cc !important; }}
.xtermBgColor12 {{ background-color: #9ab7cc; }}
.xtermColor13 {{ color: #c2a3b6 !important; }}
.xtermBgColor13 {{ background-color: #c2a3b6; }}
.xtermColor14 {{ color: #8cbcc0 !important; }}
.xtermBgColor14 {{ background-color: #8cbcc0; }}
.xtermColor15 {{ color: #ffffff !important; }}
.xtermBgColor15 {{ background-color: #ffffff; }}
{xterm_256}

.editor_dark.ace_editor_theme a {{
  color: {accent_bright} !important;
}}

.ace_layer {{ z-index: 3; }}
.ace_layer.ace_print-margin-layer {{ z-index: 2; }}
.ace_layer.ace_marker-layer {{ z-index: 1; }}

/* --- Autocomplete & Menus --- */
.rstudio-themes-dark-menus .ace_editor.ace_autocomplete {{
  background: #000000 !important;
  border: solid 1px {border_strong} !important;
  color: {fg} !important;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.9) !important;
}}

.rstudio-themes-dark-menus .ace_editor.ace_autocomplete .ace_marker-layer .ace_active-line,
.rstudio-themes-dark-menus .ace_editor.ace_autocomplete .ace_marker-layer .ace_line-hover {{
  background: {surface_active} !important;
  border-left: 2px solid {accent_bright} !important;
}}

/* ==========================================================================
   FULL RSTUDIO WORKBENCH #000000 CHROME OVERRIDES
   Turns outer toolbars, pane tabs, splitters, Environment, Files, Data Grid,
   menus, and dialogs pure #000000 pitch black with Vespera amber accents.
   ========================================================================== */
.rstudio-themes-flat .rstudio-themes-dark-grey,
.rstudio-themes-flat .rstudio-themes-dark-grey .rstudio-themes-background,
.rstudio-themes-dark-grey,
.rstudio-themes-background {{
  background: #000000 !important;
  background-color: #000000 !important;
  color: {fg} !important;
}}

/* Main & secondary toolbars */
.rstudio-themes-flat .rstudio-themes-dark-grey .rstheme_toolbarWrapper,
.rstudio-themes-flat .rstudio-themes-dark-grey .rstheme_secondaryToolbar,
.rstheme_toolbarWrapper,
.rstheme_secondaryToolbar {{
  background: #000000 !important;
  background-color: #000000 !important;
  border-color: {border} !important;
  border-bottom: 1px solid {border} !important;
}}

/* Pane Splitters / Draggers */
.rstudio-themes-dark-grey .gwt-SplitLayoutPanel-HDragger,
.rstudio-themes-dark-grey .gwt-SplitLayoutPanel-VDragger,
.gwt-SplitLayoutPanel-HDragger,
.gwt-SplitLayoutPanel-VDragger {{
  background: #000000 !important;
  border-color: {border} !important;
}}

.rstudio-themes-dark-grey .gwt-SplitLayoutPanel-HDragger:hover,
.rstudio-themes-dark-grey .gwt-SplitLayoutPanel-VDragger:hover,
.rstudio-themes-dark-grey .gwt-SplitLayoutPanel-HDragger.gwt-SplitLayoutPanel-HDragger-focused,
.rstudio-themes-dark-grey .gwt-SplitLayoutPanel-VDragger.gwt-SplitLayoutPanel-VDragger-focused {{
  background: {accent} !important;
}}

/* Tab Strips & Tab Headers (Source, Console, Environment, Files/Plots/Packages) */
.rstudio-themes-dark-grey .gwt-TabLayoutPanelTabs,
.rstudio-themes-flat .rstudio-themes-dark-grey .gwt-TabLayoutPanelTabs,
.rstudio-themes-dark-grey .rstheme_multiPodUtilityTabArea,
.rstudio-themes-dark-grey .rstheme_minimizedWindowObject .rstheme_center,
.gwt-TabLayoutPanelTabs {{
  background: #000000 !important;
  background-color: #000000 !important;
  background-image: none !important;
  border-color: {border} !important;
}}

/* Inactive Tabs */
.rstudio-themes-dark-grey .gwt-TabLayoutPanelTab,
.rstudio-themes-flat .rstudio-themes-dark-grey .gwt-TabLayoutPanelTab {{
  background: #000000 !important;
  color: {fg_muted} !important;
  border-color: {border} !important;
}}

.rstudio-themes-dark-grey .gwt-TabLayoutPanelTab table.rstheme_tabLayoutCenter {{
  background: #000000 !important;
  border-color: {border} !important;
  color: {fg_muted} !important;
}}

.rstudio-themes-dark-grey .gwt-TabLayoutPanelTab:hover table.rstheme_tabLayoutCenter {{
  background: {surface_hover} !important;
  color: {fg} !important;
}}

/* Active Selected Tab — Vespera signature top amber bar */
.rstudio-themes-dark-grey .gwt-TabLayoutPanelTab.gwt-TabLayoutPanelTab-selected,
.rstudio-themes-dark-grey .gwt-TabLayoutPanelTab.gwt-TabLayoutPanelTab-selected table.rstheme_tabLayoutCenter {{
  background: #000000 !important;
  background-color: #000000 !important;
  color: #f5f1e9 !important;
  border-top: 2px solid {accent} !important;
  border-left: 1px solid {border} !important;
  border-right: 1px solid {border} !important;
  border-bottom: 1px solid #000000 !important;
}}

.rstudio-themes-dark-grey .gwt-TabLayoutPanelTab.gwt-TabLayoutPanelTab-selected .gwt-Label {{
  color: #f5f1e9 !important;
}}

/* Pane Content Containers, Environment, History, Files, Connections, Data Viewer */
.rstudio-themes-dark .gwt-TabLayoutPanelContent,
.rstudio-themes-dark .gwt-TabLayoutPanelContentContainer,
.rstudio-themes-dark .dataGridWidget,
.rstudio-themes-dark-grey .dataGridHeader,
.rstudio-themes-dark .breadcrumb {{
  background: #000000 !important;
  background-color: #000000 !important;
  border-color: {border} !important;
  color: {fg} !important;
}}

/* Popup Menus, Context Menus, Suggest Popups & Dialogs */
.rstudio-themes-dark-menus,
.rstudio-themes-dark-menus .gwt-MenuBar,
.rstudio-themes-dark-menus .gwt-MenuBarPopup,
.rstudio-themes-dark-menus .popupContent,
.rstudio-themes-dark-menus .gwt-SuggestBoxPopup,
.rstudio-themes-dark.rstudio-theme-aware-dialog,
.rstudio-themes-dark.gwt-DialogBox {{
  background: #000000 !important;
  background-color: #000000 !important;
  border-color: {border_strong} !important;
  color: {fg} !important;
}}

.rstudio-themes-dark-menus .gwt-MenuItem.gwt-MenuItem-selected,
.rstudio-themes-dark-menus .subMenuIcon-selected,
.rstudio-themes-dark-menus .gwt-SuggestBoxPopup .item-selected {{
  background: {surface_active} !important;
  background-color: {surface_active} !important;
  color: {accent_bright} !important;
}}

/* Links & Hyperlinks across Environment / Files / Help Breadcrumbs */
.rstudio-themes-dark .rstudio-HyperlinkLabel,
.rstudio-themes-dark a {{
  color: {accent_bright} !important;
}}

/* Rainbow Indent Guides (Vespera warm metallic spectrum) */
.rstudio_rainbow_indent_guides .ace_line .ace_indent-guide:nth-child(7n+1) {{
  background: linear-gradient(to left, {accent}99 1px, transparent 1px, transparent);
}}
.rstudio_rainbow_indent_guides .ace_line .ace_indent-guide:nth-child(7n+2) {{
  background: linear-gradient(to left, {type_slate}99 1px, transparent 1px, transparent);
}}
.rstudio_rainbow_indent_guides .ace_line .ace_indent-guide:nth-child(7n+3) {{
  background: linear-gradient(to left, {string_ember}99 1px, transparent 1px, transparent);
}}
.rstudio_rainbow_indent_guides .ace_line .ace_indent-guide:nth-child(7n+4) {{
  background: linear-gradient(to left, {num_brass}99 1px, transparent 1px, transparent);
}}
.rstudio_rainbow_indent_guides .ace_line .ace_indent-guide:nth-child(7n+5) {{
  background: linear-gradient(to left, {ok_col}99 1px, transparent 1px, transparent);
}}
.rstudio_rainbow_indent_guides .ace_line .ace_indent-guide:nth-child(7n+6) {{
  background: linear-gradient(to left, {prop_limestone}99 1px, transparent 1px, transparent);
}}
.rstudio_rainbow_indent_guides .ace_line .ace_indent-guide:nth-child(7n+7) {{
  background: linear-gradient(to left, {accent_bright}99 1px, transparent 1px, transparent);
}}
"""


def main() -> None:
    vespera_css = build_theme(
        theme_name="Vespera",
        fg="#dedad2",
        fg_muted="#736c62",
        border="#171512",
        border_strong="#24201b",
        surface_hover="#0b0a08",
        surface_active="#14120f",
        accent="#d49b38",
        accent_bright="#e6ae49",
        accent_selection="rgba(212, 155, 56, 0.24)",
        func_gold="#edc374",
        string_ember="#c9865d",
        type_slate="#7da1b8",
        prop_limestone="#b8c4cc",
        num_brass="#c9b382",
        comment_col="#666057",
        err_col="#d96255",
        ok_col="#7fa87f",
    )

    stealth_css = build_theme(
        theme_name="Vespera Stealth",
        fg="#d4d6d8",
        fg_muted="#636870",
        border="#141618",
        border_strong="#1e2226",
        surface_hover="#090a0c",
        surface_active="#101214",
        accent="#b8893a",
        accent_bright="#cc9a45",
        accent_selection="rgba(184, 137, 58, 0.20)",
        func_gold="#dbb269",
        string_ember="#ad7d5c",
        type_slate="#849fb3",
        prop_limestone="#9fb0bf",
        num_brass="#b8a784",
        comment_col="#555b63",
        err_col="#cc5e52",
        ok_col="#6d9676",
    )

    for folder in (OUT_STANDALONE, OUT_REPO):
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "Vespera.rstheme").write_text(vespera_css, encoding="utf-8")
        (folder / "Vespera-Stealth.rstheme").write_text(stealth_css, encoding="utf-8")

    install_r = '''# Install & Apply Vespera (#000000 Pitch-Black OLED Theme) in RStudio
if (!requireNamespace("rstudioapi", quietly = TRUE)) install.packages("rstudioapi")

rstudioapi::addTheme(
  "https://raw.githubusercontent.com/mukeshraj19/vespera-black/main/rstudio/Vespera.rstheme",
  apply = TRUE,
  force = TRUE
)

rstudioapi::addTheme(
  "https://raw.githubusercontent.com/mukeshraj19/vespera-black/main/rstudio/Vespera-Stealth.rstheme",
  apply = FALSE,
  force = TRUE
)
'''
    (OUT_STANDALONE / "install_vespera.R").write_text(install_r, encoding="utf-8")
    (OUT_REPO / "install_vespera.R").write_text(install_r, encoding="utf-8")
    print("SUCCESS: Built Vespera.rstheme and Vespera-Stealth.rstheme")


if __name__ == "__main__":
    main()
