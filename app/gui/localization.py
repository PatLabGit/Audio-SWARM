"""GUI adapter over the core language catalog and settings store.

All catalog/settings logic lives in ``app.core.i18n`` and ``app.core.settings``;
this mixin only exposes it under the names the Tk widgets already use and
rebuilds the interface when the language changes.
"""
from __future__ import annotations

from app.core.settings import GRADIENT_KEYS


class LocalizationMixin:
    # -- language catalog (delegates to ``self.i18n``: an ``app.core.i18n.Translator``) --
    @property
    def language_code(self):
        return self.i18n.code

    @property
    def translations(self):
        return self.i18n.translations

    @property
    def available_languages(self):
        return self._available_languages

    @available_languages.setter
    def available_languages(self, languages):
        self._available_languages = languages

    def discover_languages(self):
        """Discover valid language catalogs directly from the languages directory."""
        return self.i18n.discover_languages()

    def load_language(self, language_code):
        """Load a JSON language catalog; untranslated strings fall back to English."""
        self.i18n.load(language_code)

    def tr(self, text):
        """Return a non-empty translation, falling back to source text."""
        return self.i18n.translate(text)

    # -- settings persistence (delegates to ``self.settings_store``) ------------------
    def save_settings(self):
        """Persist settings without discarding keys introduced by other features."""
        save_gradient = self.save_gradient_setting.get()
        image_only_var = getattr(self, "generate_image_only", None)
        changes = {
            "language": self.language_code,
            "theme": getattr(self, "theme_name", "Dark"),
            "recent_colors": list(getattr(self, "recent_colors", []))[:20],
            "generate_image_only": bool(image_only_var.get()) if image_only_var is not None else False,
            "save_gradient_setting": save_gradient,
        }
        if save_gradient:
            changes["reverse_color_map"] = self.reverse_color_map.get()
            changes["gradient_nodes"] = self.color_nodes
        self.settings_store.update(changes, remove=GRADIENT_KEYS)

    # -- interface ---------------------------------------------------------------------
    def change_language(self, _event=None):
        """Reload the interface in the selected language while preserving settings."""
        selected_code = self.language_codes_by_name.get(self.language_menu.get(), "en")
        if selected_code == self.language_code:
            return
        self.load_language(selected_code)
        self.save_settings()
        self.root.title(self.tr("Audio-SWARM — Audio Waveform & Artwork Studio"))
        # Keep generated preview PhotoImages and per-mode paths across language rebuilds.
        # Recreated widgets can display the existing image without regenerating it.
        # Recreate root-level widgets so all localized labels and dialogs refresh.
        for child in self.root.winfo_children():
            child.destroy()
        self.setup_ui_layout()
