"""Sinusoidal wave controls shared by Sound Wave Maker (linear) and Circular (ring).

Only widgets and variable handling live here. The numbers are handed to the
independent renderer in ``app.core.sinusoidal`` through ``WaveformSettings.extra``.
"""
from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from app.core.sinusoidal import (
    SINUSOIDAL_ENVELOPES,
    SINUSOIDAL_SHAPES,
    SinusoidalEnvelope,
    SinusoidalMode,
    SinusoidalParams,
    SinusoidalShape,
)

# Display labels are translated through the language catalogs; values never are.
SHAPE_LABELS = {
    SinusoidalShape.SINE: "Sine",
    SinusoidalShape.TRIANGLE: "Triangle",
    SinusoidalShape.SAWTOOTH: "Sawtooth",
    SinusoidalShape.SQUARE: "Square",
}
ENVELOPE_LABELS = {
    SinusoidalEnvelope.AUDIO: "Follow audio",
    SinusoidalEnvelope.SOFT: "Soft",
    SinusoidalEnvelope.SHARP: "Sharp",
    SinusoidalEnvelope.BELL: "Bell",
    SinusoidalEnvelope.EDGES: "Edges",
    SinusoidalEnvelope.FADE_IN: "Fade in",
    SinusoidalEnvelope.FADE_OUT: "Fade out",
    SinusoidalEnvelope.FLAT: "Flat",
}
MIN_RING_GAP = 0.03


class SinusoidalTabMixin:
    def _sinusoidal_vars(self, mode):
        """Return (creating on first use) the Tk variables for ``mode``."""
        store = self.__dict__.setdefault("_sinusoidal_state", {})
        if mode not in store:
            defaults = SinusoidalParams()
            store[mode] = {
                "cycles": tk.IntVar(value=defaults.cycles),
                "amplitude": tk.DoubleVar(value=defaults.amplitude),
                "compression": tk.DoubleVar(value=defaults.compression),
                "shape": tk.StringVar(value=defaults.shape),
                "roundness": tk.DoubleVar(value=defaults.roundness),
                "envelope": tk.StringVar(value=defaults.envelope),
                "line_width": tk.DoubleVar(value=defaults.line_width),
                "inner_radius": tk.DoubleVar(value=defaults.inner_radius),
                "outer_radius": tk.DoubleVar(value=defaults.outer_radius),
            }
        return store[mode]

    def sinusoidal_params(self, mode):
        """Current settings of ``mode`` as a validated ``SinusoidalParams``."""
        v = self._sinusoidal_vars(mode)
        inner = min(max(float(v["inner_radius"].get()), 0.05), 0.95)
        outer = min(max(float(v["outer_radius"].get()), inner + MIN_RING_GAP), 0.98)
        inner = min(inner, outer - MIN_RING_GAP)
        return SinusoidalParams(
            cycles=int(v["cycles"].get()), amplitude=float(v["amplitude"].get()),
            compression=float(v["compression"].get()), shape=v["shape"].get(),
            roundness=float(v["roundness"].get()), envelope=v["envelope"].get(),
            line_width=float(v["line_width"].get()), inner_radius=inner, outer_radius=outer,
        )

    def build_sinusoidal_controls(self, parent, mode, panel_bg):
        """Grid the controls for ``mode`` ("linear" or "circular") into ``parent``."""
        v = self._sinusoidal_vars(mode)
        parent.columnconfigure(1, weight=1)
        row = 0

        def slider(label, key, low, high, step):
            nonlocal row
            tk.Label(parent, text=self.tr(label), bg=panel_bg, fg="#ffffff").grid(row=row, column=0, sticky="w", pady=1)
            tk.Scale(parent, from_=low, to=high, resolution=step, orient="horizontal", variable=v[key],
                     bg=panel_bg, fg="#ffffff", highlightthickness=0, length=520).grid(
                row=row, column=1, sticky="ew", padx=10, pady=0)
            row += 1

        def choice(label, key, labels, values):
            nonlocal row
            tk.Label(parent, text=self.tr(label), bg=panel_bg, fg="#ffffff").grid(row=row, column=0, sticky="w", pady=2)
            names = [self.tr(labels[value]) for value in values]
            combo = ttk.Combobox(parent, values=names, state="readonly", width=24)
            combo.current(values.index(v[key].get()) if v[key].get() in values else 0)
            combo.bind("<<ComboboxSelected>>", lambda _e, c=combo, k=key: v[k].set(values[c.current()]))
            combo.grid(row=row, column=1, sticky="w", padx=10, pady=2)
            row += 1

        slider("Oscillation Cycles:", "cycles", 1, 1000, 1)
        slider("Amplitude:", "amplitude", 0.05, 1.0, 0.01)
        slider("Compression:", "compression", -1.0, 1.0, 0.05)
        choice("Wave Shape:", "shape", SHAPE_LABELS, SINUSOIDAL_SHAPES)
        slider("Peak Roundness:", "roundness", 0.0, 1.0, 0.05)
        choice("Envelope:", "envelope", ENVELOPE_LABELS, SINUSOIDAL_ENVELOPES)
        slider("Line Width:", "line_width", 0.5, 16.0, 0.5)
        if mode == SinusoidalMode.CIRCULAR:
            slider("Inner Radius:", "inner_radius", 0.05, 0.95, 0.01)
            slider("Outer Radius:", "outer_radius", 0.10, 0.98, 0.01)

    def build_sinusoidal_linear_tab(self, notebook, page_bg, panel_bg, index=2):
        """Add the Sinusoidal sub-tab to Sound Wave Maker, beside Waveform Style."""
        tab = tk.Frame(notebook, bg=page_bg)
        notebook.insert(index, tab, text=self.tr("Sinusoidal"))
        panel = tk.Frame(tab, bg=panel_bg, padx=10, pady=6)
        panel.pack(fill="both", expand=True, padx=10, pady=8)
        controls = tk.Frame(panel, bg=panel_bg)
        controls.pack(fill="both", expand=True)
        self.build_sinusoidal_controls(controls, SinusoidalMode.LINEAR, panel_bg)
        self.sinusoidal_linear_tab = tab
        # The style follows the last sub-tab used: Sinusoidal -> wave; Canvas or Waveform
        # Style -> bars; Colors keeps the previous choice so either can be previewed there.
        self.sinusoidal_linear_active = False
        notebook.bind("<<NotebookTabChanged>>", lambda _e: self._track_sinusoidal_tab(notebook, tab), add="+")

    def _track_sinusoidal_tab(self, notebook, tab):
        try:
            selected = str(notebook.select())
            index = notebook.index(notebook.select())
        except tk.TclError:
            return
        if selected == str(tab):
            self.sinusoidal_linear_active = True
        elif index < notebook.index(tab):  # Canvas & Resolution, Waveform Style
            self.sinusoidal_linear_active = False

    def sinusoidal_linear_extra(self):
        """Extra settings for Sound Wave Maker: sinusoidal while that style is the active one."""
        if not getattr(self, "sinusoidal_linear_active", False):
            return {}
        return {"sinusoidal_linear": self.sinusoidal_params(SinusoidalMode.LINEAR)}

    def sinusoidal_circular_extra(self):
        """Extra settings entries for the circular Sinusoidal mode."""
        return {"sinusoidal_circular": self.sinusoidal_params(SinusoidalMode.CIRCULAR)}
