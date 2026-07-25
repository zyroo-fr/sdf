"""Authentic official colour palettes for the built-in theme names.

Textual ships approximations of popular themes (and maps their roles oddly, e.g.
catppuccin-mocha uses peach as the accent instead of the signature pink). We
register faithful versions under the same names so the editor really looks like
catppuccin, gruvbox, nord, ... The role mapping is deliberate:

  accent   -> the theme's signature / most colourful hue (headings, focus border)
  primary  -> the main blue/base accent (panel borders, bullets)
  secondary-> a complementary purple/violet
  success/warning/error -> green / yellow / red from the palette
  background/surface/panel/foreground -> the palette's base / surfaces / text

Only colours change; transparency is independent of the palette and keeps
working. Names match Textual's built-ins so these override them.
"""

from __future__ import annotations

from textual.theme import Theme

# name, dict of Theme kwargs (official hex codes).
_PALETTES = [
    # --- Catppuccin (https://catppuccin.com) --------------------------------
    dict(name="catppuccin-mocha", dark=True,
         background="#1e1e2e", surface="#313244", panel="#45475a", foreground="#cdd6f4",
         primary="#89b4fa", secondary="#cba6f7", accent="#f5c2e7",
         success="#a6e3a1", warning="#f9e2af", error="#f38ba8"),
    dict(name="catppuccin-macchiato", dark=True,
         background="#24273a", surface="#363a4f", panel="#494d64", foreground="#cad3f5",
         primary="#8aadf4", secondary="#c6a0f6", accent="#f5bde6",
         success="#a6da95", warning="#eed49f", error="#ed8796"),
    dict(name="catppuccin-frappe", dark=True,
         background="#303446", surface="#414559", panel="#51576d", foreground="#c6d0f5",
         primary="#8caaee", secondary="#ca9ee6", accent="#f4b8e4",
         success="#a6d189", warning="#e5c890", error="#e78284"),
    dict(name="catppuccin-latte", dark=False,
         background="#eff1f5", surface="#ccd0da", panel="#bcc0cc", foreground="#4c4f69",
         primary="#1e66f5", secondary="#8839ef", accent="#ea76cb",
         success="#40a02b", warning="#df8e1d", error="#d20f39"),
    # --- Gruvbox (https://github.com/morhetz/gruvbox) -----------------------
    dict(name="gruvbox", dark=True,
         background="#282828", surface="#3c3836", panel="#504945", foreground="#ebdbb2",
         primary="#83a598", secondary="#d3869b", accent="#fabd2f",
         success="#b8bb26", warning="#fe8019", error="#fb4934"),
    # --- Nord (https://www.nordtheme.com) -----------------------------------
    dict(name="nord", dark=True,
         background="#2e3440", surface="#3b4252", panel="#434c5e", foreground="#eceff4",
         primary="#88c0d0", secondary="#81a1c1", accent="#8fbcbb",
         success="#a3be8c", warning="#ebcb8b", error="#bf616a"),
    # --- Dracula (https://draculatheme.com) ---------------------------------
    dict(name="dracula", dark=True,
         background="#282a36", surface="#44475a", panel="#6272a4", foreground="#f8f8f2",
         primary="#bd93f9", secondary="#8be9fd", accent="#ff79c6",
         success="#50fa7b", warning="#f1fa8c", error="#ff5555"),
    # --- Tokyo Night (https://github.com/enkia/tokyo-night-vscode-theme) ----
    dict(name="tokyo-night", dark=True,
         background="#1a1b26", surface="#24283b", panel="#414868", foreground="#c0caf5",
         primary="#7aa2f7", secondary="#bb9af7", accent="#7dcfff",
         success="#9ece6a", warning="#e0af68", error="#f7768e"),
    # --- Solarized (https://ethanschoonover.com/solarized) ------------------
    dict(name="solarized-dark", dark=True,
         background="#002b36", surface="#073642", panel="#586e75", foreground="#93a1a1",
         primary="#268bd2", secondary="#6c71c4", accent="#2aa198",
         success="#859900", warning="#b58900", error="#dc322f"),
    dict(name="solarized-light", dark=False,
         background="#fdf6e3", surface="#eee8d5", panel="#93a1a1", foreground="#657b83",
         primary="#268bd2", secondary="#6c71c4", accent="#2aa198",
         success="#859900", warning="#b58900", error="#dc322f"),
    # --- Rosé Pine (https://rosepinetheme.com) ------------------------------
    dict(name="rose-pine", dark=True,
         background="#191724", surface="#1f1d2e", panel="#26233a", foreground="#e0def4",
         primary="#c4a7e7", secondary="#9ccfd8", accent="#ebbcba",
         success="#31748f", warning="#f6c177", error="#eb6f92"),
    dict(name="rose-pine-moon", dark=True,
         background="#232136", surface="#2a273f", panel="#393552", foreground="#e0def4",
         primary="#c4a7e7", secondary="#9ccfd8", accent="#ea9a97",
         success="#3e8fb0", warning="#f6c177", error="#eb6f92"),
    dict(name="rose-pine-dawn", dark=False,
         background="#faf4ed", surface="#fffaf3", panel="#f2e9e1", foreground="#575279",
         primary="#907aa9", secondary="#56949f", accent="#d7827e",
         success="#286983", warning="#ea9d34", error="#b4637a"),
    # --- Monokai ------------------------------------------------------------
    dict(name="monokai", dark=True,
         background="#272822", surface="#3e3d32", panel="#49483e", foreground="#f8f8f2",
         primary="#66d9ef", secondary="#ae81ff", accent="#f92672",
         success="#a6e22e", warning="#e6db74", error="#fd971f"),
    # --- Flexoki (https://stephango.com/flexoki) ----------------------------
    dict(name="flexoki", dark=True,
         background="#100f0f", surface="#1c1b1a", panel="#282726", foreground="#cecdc3",
         primary="#4385be", secondary="#8b7ec8", accent="#ce5d97",
         success="#879a39", warning="#d0a215", error="#d14d41"),
    # --- Nord-like extras kept faithful: One Dark / One Light ---------------
    dict(name="atom-one-dark", dark=True,
         background="#282c34", surface="#333842", panel="#3e4451", foreground="#abb2bf",
         primary="#61afef", secondary="#c678dd", accent="#e06c75",
         success="#98c379", warning="#e5c07b", error="#be5046"),
    # --- Textual's own defaults, made explicit (Textual derives these at
    #     runtime with no fixed `surface`, which both looks flat and is what
    #     made a transparent editor crash on them; concrete colours fix both).
    dict(name="textual-dark", dark=True,
         background="#1e1e1e", surface="#2a2a2a", panel="#3a3a3a", foreground="#e0e0e0",
         primary="#4ea1ff", secondary="#a684ff", accent="#ff79c6",
         success="#4ebf71", warning="#ffcc66", error="#ff5f5f"),
    dict(name="textual-light", dark=False,
         background="#f5f5f5", surface="#e8e8e8", panel="#d8d8d8", foreground="#1c1c1c",
         primary="#0066cc", secondary="#7c3aed", accent="#d6336c",
         success="#2e7d32", warning="#b26a00", error="#c62828"),
    # --- ANSI themes: Textual leaves these tied to the terminal's own palette
    #     (background: ansi_default), so they never look like a real theme and
    #     stay see-through even with transparency off. Give them concrete
    #     palettes so they behave like every other theme.
    dict(name="ansi-dark", dark=True,
         background="#121212", surface="#1e1e1e", panel="#2e2e2e", foreground="#cccccc",
         primary="#5f87ff", secondary="#af87ff", accent="#ff87d7",
         success="#87d787", warning="#ffd75f", error="#ff5f5f"),
    dict(name="ansi-light", dark=False,
         background="#fafafa", surface="#ededed", panel="#dcdcdc", foreground="#1a1a1a",
         primary="#005faf", secondary="#8700af", accent="#d70087",
         success="#008700", warning="#af8700", error="#d70000"),
]

OFFICIAL_THEME_NAMES = frozenset(p["name"] for p in _PALETTES)


def register_official_themes(app) -> None:
    """Register the authentic palettes, overriding Textual's same-name built-ins."""
    for palette in _PALETTES:
        try:
            app.register_theme(Theme(**palette))
        except Exception:
            pass  # never let a bad palette stop the app from starting
