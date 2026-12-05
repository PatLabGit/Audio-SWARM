"""Open-file dialog that remembers its size and position in settings.json.

On Linux Tk draws its own dialog window, so its geometry can be restored and
saved. On Windows and macOS the operating system's native dialog is used; it is
not a Tk window, so the OS keeps its own size and position and nothing is stored.
"""
from __future__ import annotations

import re
import tkinter as tk
from tkinter import filedialog

_GEOMETRY = re.compile(r"^(\d+)x(\d+)([+-]\d+)([+-]\d+)$")
POLL_MS = 100


# Tk's own (Linux) dialogs: window names used by tk_getOpenFile and tk_chooseDirectory.
FILE_DIALOG_NAME = "__tk_filedialog"
DIRECTORY_DIALOG_NAME = "__tk_choosedir"


def _dialog_path(parent, name: str = FILE_DIALOG_NAME) -> str:
    base = str(parent)
    return "." + name if base == "." else base + "." + name


def _fit_to_screen(geometry: str, screen_width: int, screen_height: int) -> str | None:
    """Keep a saved geometry visible if the screen layout changed since it was saved."""
    match = _GEOMETRY.match(geometry or "")
    if not match:
        return None
    width, height = min(int(match[1]), screen_width), min(int(match[2]), screen_height)
    x = max(0, min(int(match[3]), screen_width - width))
    y = max(0, min(int(match[4]), screen_height - height))
    return f"{width}x{height}+{x}+{y}"


def ask_open_filename_remembered(parent, store, settings_key: str, **options) -> str:
    """``filedialog.askopenfilename`` that restores/saves the dialog geometry under ``settings_key``."""
    return _ask_remembered(filedialog.askopenfilename, (FILE_DIALOG_NAME,), parent, store, settings_key, options)


def ask_directory_remembered(parent, store, settings_key: str, **options) -> str:
    """``filedialog.askdirectory`` that restores/saves the dialog geometry under ``settings_key``."""
    return _ask_remembered(filedialog.askdirectory, (DIRECTORY_DIALOG_NAME, FILE_DIALOG_NAME), parent, store, settings_key, options)


def _ask_remembered(dialog, names, parent, store, settings_key, options) -> str:
    paths = [_dialog_path(parent, name) for name in names]
    state = {"applied": False, "last": None, "job": None}

    def watch():
        try:
            path = next((candidate for candidate in paths if parent.tk.call("winfo", "exists", candidate)), None)
            if path:
                if not state["applied"]:
                    state["applied"] = True
                    saved = _fit_to_screen(store.load().get(settings_key, ""),
                                           parent.winfo_screenwidth(), parent.winfo_screenheight())
                    if saved:
                        parent.tk.call("wm", "geometry", path, saved)
                else:
                    state["last"] = str(parent.tk.call("winfo", "geometry", path))
        except tk.TclError:
            pass
        state["job"] = parent.after(POLL_MS, watch)

    state["job"] = parent.after(20, watch)
    try:
        selected = dialog(parent=parent, **options)
    finally:
        if state["job"] is not None:
            parent.after_cancel(state["job"])
    if state["last"] and _GEOMETRY.match(state["last"]) and state["last"] != store.load().get(settings_key):
        store.update({settings_key: state["last"]}, quiet=True)
    return selected
