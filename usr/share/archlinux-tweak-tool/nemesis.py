# =================================================================
# =                  Author: Erik Dubois                          =
# =================================================================
"""Twin-only: swap production Kiro packages for their -nemesis twins."""

import functions as fn

# Only packages with a built twin in nemesis_repo; everything else (kiro-rofi, kiro-powermenu, kiro-mate,
# kiro-cinnamon, kiro-plasma-meta, kiro-*-keybindings) has no twin and stays production.
TWINS = {
    "kiro-awesome": "kiro-awesome-nemesis",
    "kiro-bspwm": "kiro-bspwm-nemesis",
    "kiro-chadwm": "kiro-chadwm-nemesis",
    "kiro-dusk": "kiro-dusk-nemesis",
    "kiro-hlwm": "kiro-hlwm-nemesis",
    "kiro-i3": "kiro-i3-nemesis",
    "kiro-leftwm": "kiro-leftwm-nemesis",
    "kiro-qtile": "kiro-qtile-nemesis",
    "kiro-xfce": "kiro-xfce-nemesis",
    "kiro-polybar": "kiro-polybar-nemesis",
    "ohmychadwm": "ohmychadwm-nemesis",
    "kiro-dwl": "kiro-dwl-nemesis",
    "kiro-hyprland-caelestia": "kiro-hyprland-caelestia-nemesis",
    "kiro-hyprland-dms": "kiro-hyprland-dms-nemesis",
    "kiro-hyprland-impasto": "kiro-hyprland-impasto-nemesis",
    "kiro-hyprland-noctalia": "kiro-hyprland-noctalia-nemesis",
    "kiro-labwc": "kiro-labwc-nemesis",
    "kiro-mango": "kiro-mango-nemesis",
    "kiro-niri-dms": "kiro-niri-dms-nemesis",
    "kiro-niri-noctalia": "kiro-niri-noctalia-nemesis",
    "kiro-river": "kiro-river-nemesis",
    "kiro-scroll": "kiro-scroll-nemesis",
    "kiro-sway": "kiro-sway-nemesis",
    "kiro-wayfire": "kiro-wayfire-nemesis",
}

# Twins that ship their own "Kiro <WM>" login entry instead of the upstream session file.
SESSIONS = {
    "awesome": "kiro-awesome",
    "bspwm": "kiro-bspwm",
    "hlwm": "kiro-herbstluftwm",
    "i3": "kiro-i3",
    "leftwm": "kiro-leftwm",
    "qtile": "kiro-qtile",
    "xfce": "kiro-xfce",
}

# desktopr install lists (module globals) that carry twin packages; desktop keys like "ohmychadwm" are never touched.
DESKTOP_LISTS = ("awesome", "bspwm", "chadwm", "dusk", "hlwm", "i3", "leftwm", "ohmychadwm", "qtile", "xfce")


def swap(packages):
    """Return the package list with every production name that has a twin replaced by the twin."""
    return [TWINS.get(p, p) for p in packages]


def apply_desktopr(module):
    """Swap the install lists in place, so dicts holding the same list objects see the twins too."""
    for name in DESKTOP_LISTS:
        packages = getattr(module, name, None)
        if isinstance(packages, list):
            packages[:] = swap(packages)
    fn.debug_print(f"[nemesis] desktop lists swapped to twins: {', '.join(DESKTOP_LISTS)}")


def apply_wayland(wms):
    """Point every Wayland edition's install and remove package at its twin."""
    for wm in wms:
        wm["pkgname"] = TWINS.get(wm["pkgname"], wm["pkgname"])
        wm["remove"] = swap(wm["remove"])
