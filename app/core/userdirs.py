"""Locate the user's Pictures and Music folders on Windows, macOS and Linux (no GUI dependencies).

The folder is asked of the operating system instead of being guessed from its
English name, because it can be localised ("Bilder", "Imágenes", "Изображения"...)
or relocated (OneDrive, a second disk, ``~/.config/user-dirs.dirs``).
"""
from __future__ import annotations

import os
import re
import subprocess
import sys

# Windows Known Folder ids (Pictures, Music) and the matching XDG names.
_WINDOWS_IDS = {
    "PICTURES": (0x33E28130, 0x4E1E, 0x4676, (0x83, 0x5A, 0x98, 0x39, 0x5C, 0x3B, 0xC3, 0xBB)),
    "MUSIC": (0x4BD8D571, 0x6D19, 0x48D3, (0xBE, 0x97, 0x42, 0x22, 0x20, 0x08, 0x0E, 0x43)),
}
_FOLDER_NAMES = {"PICTURES": "Pictures", "MUSIC": "Music"}


def _windows_folder(kind: str) -> str | None:
    """Known Folder API: follows localisation and OneDrive redirection."""
    try:
        import ctypes
        from ctypes import wintypes

        class GUID(ctypes.Structure):
            _fields_ = [("Data1", wintypes.DWORD), ("Data2", wintypes.WORD),
                        ("Data3", wintypes.WORD), ("Data4", ctypes.c_ubyte * 8)]

        data1, data2, data3, data4 = _WINDOWS_IDS[kind]
        folder_id = GUID(data1, data2, data3, (ctypes.c_ubyte * 8)(*data4))
        buffer = ctypes.c_wchar_p()
        result = ctypes.windll.shell32.SHGetKnownFolderPath(ctypes.byref(folder_id), 0, None, ctypes.byref(buffer))
        if result == 0 and buffer.value:
            path = buffer.value
            ctypes.windll.ole32.CoTaskMemFree(buffer)
            return path
    except Exception:
        pass
    return None


def _linux_folder(kind: str, home: str) -> str | None:
    """XDG user directory (localised name), from the environment, the config file or xdg-user-dir."""
    variable = f"XDG_{kind}_DIR"
    pattern = re.compile(r'^\s*' + variable + r'\s*=\s*"(.*)"\s*$')
    value = os.environ.get(variable)
    if not value:
        config_home = os.environ.get("XDG_CONFIG_HOME") or os.path.join(home, ".config")
        try:
            with open(os.path.join(config_home, "user-dirs.dirs"), "r", encoding="utf-8") as handle:
                for line in handle:
                    match = pattern.match(line)
                    if match:
                        value = match.group(1)
        except OSError:
            pass
    if value:
        return value.replace("$HOME", home)
    try:
        output = subprocess.run(["xdg-user-dir", kind], capture_output=True, text=True, timeout=2, check=False)
        return output.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def user_directory(kind: str) -> str:
    """Return the Pictures or Music folder (``kind`` is "PICTURES" or "MUSIC"), else the home folder."""
    home = os.path.expanduser("~")
    candidates: list[str | None] = []
    if sys.platform.startswith("win"):
        candidates.append(_windows_folder(kind))
    elif sys.platform != "darwin":
        candidates.append(_linux_folder(kind, home))
    # macOS always stores them as ~/Pictures and ~/Music on disk (Finder shows the localised name).
    candidates.append(os.path.join(home, _FOLDER_NAMES[kind]))
    for candidate in candidates:
        if candidate and os.path.isdir(candidate):
            return os.path.normpath(candidate)
    return home


def pictures_directory() -> str:
    return user_directory("PICTURES")


def music_directory() -> str:
    return user_directory("MUSIC")
