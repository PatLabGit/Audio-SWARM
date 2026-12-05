"""Language catalogs and translation lookup (no GUI dependencies).

Catalogs are JSON objects that map the English source text to its translation.
An empty or missing translation falls back to the source text, so adding or
removing catalog entries can never break the application.
"""
from __future__ import annotations

import json
import os


class Translator:
    """Loads one language catalog at a time and translates source strings."""

    DEFAULT_CODE = "en"

    def __init__(self, language_dir: str, code: str = DEFAULT_CODE) -> None:
        self.language_dir = str(language_dir)
        self.code = code
        self.translations: dict = {}

    # -- discovery -------------------------------------------------------------
    def discover_languages(self) -> dict[str, str]:
        """Map language code -> native display name for every valid catalog.

        English is listed first, the rest alphabetically by display name.
        """
        languages: dict[str, str] = {}
        try:
            filenames = os.listdir(self.language_dir)
        except OSError:
            filenames = []

        for filename in filenames:
            if not filename.lower().endswith(".json"):
                continue
            code = filename[:-5]
            catalog_path = os.path.join(self.language_dir, filename)
            try:
                with open(catalog_path, "r", encoding="utf-8") as catalog_file:
                    catalog = json.load(catalog_file)
            except (OSError, json.JSONDecodeError):
                continue
            if not isinstance(catalog, dict):
                continue
            # Use the catalog's native display name; older catalogs fall back to the code.
            display_name = catalog.get("_language_name", code)
            if isinstance(display_name, str) and display_name.strip():
                languages[code] = display_name.strip()

        ordered: dict[str, str] = {}
        if self.DEFAULT_CODE in languages:
            ordered[self.DEFAULT_CODE] = languages.pop(self.DEFAULT_CODE)
        for code, name in sorted(languages.items(), key=lambda item: item[1].casefold()):
            ordered[code] = name
        return ordered

    # -- loading ---------------------------------------------------------------
    def load(self, code: str) -> None:
        """Load a catalog; an unreadable catalog behaves like English (no translations)."""
        self.code = code
        catalog_path = os.path.join(self.language_dir, f"{code}.json")
        try:
            with open(catalog_path, "r", encoding="utf-8") as catalog_file:
                catalog = json.load(catalog_file)
            self.translations = catalog if isinstance(catalog, dict) else {}
        except (OSError, json.JSONDecodeError):
            self.translations = {}

    # -- lookup ----------------------------------------------------------------
    def translate(self, text: str) -> str:
        """Return a non-empty translation, falling back to the source text."""
        translated = self.translations.get(text)
        return translated if isinstance(translated, str) and translated.strip() else text

    __call__ = translate
