"""Independent sinusoidal waveform renderer (linear and circular).

This module has no GUI dependency and no knowledge of the other renderers.
Signal generation is pure NumPy; ``draw_sinusoidal`` only needs a Matplotlib
axes. The engine calls it so that the sinusoidal styles share every existing
output option (formats, backdrop, colours, embedding, video poster images).

Pipeline: phase warp (compression) -> base wave (shape, roundness) ->
envelope -> mapped to a straight line or to a ring.
"""
from __future__ import annotations

from dataclasses import dataclass, fields
from typing import Mapping

import numpy as np

TWO_PI = 2.0 * np.pi


class SinusoidalShape:
    """Base wave shapes."""
    SINE = "sine"
    TRIANGLE = "triangle"
    SAWTOOTH = "sawtooth"
    SQUARE = "square"


class SinusoidalEnvelope:
    """Amplitude envelopes along the wave."""
    AUDIO = "audio"        # follows the extracted audio amplitude as is
    SOFT = "soft"          # smoother, compressed dynamics
    SHARP = "sharp"        # stronger contrast between loud and quiet parts
    BELL = "bell"          # audio weighted toward the centre
    EDGES = "edges"        # audio weighted toward the ends
    FADE_IN = "fade_in"    # audio rising from zero
    FADE_OUT = "fade_out"  # audio falling to zero
    FLAT = "flat"          # constant amplitude, no audio


class SinusoidalMode:
    """Where the wave is drawn."""
    LINEAR = "linear"
    CIRCULAR = "circular"


SINUSOIDAL_SHAPES = (SinusoidalShape.SINE, SinusoidalShape.TRIANGLE,
                     SinusoidalShape.SAWTOOTH, SinusoidalShape.SQUARE)
SINUSOIDAL_ENVELOPES = (SinusoidalEnvelope.AUDIO, SinusoidalEnvelope.SOFT, SinusoidalEnvelope.SHARP,
                        SinusoidalEnvelope.BELL, SinusoidalEnvelope.EDGES, SinusoidalEnvelope.FADE_IN,
                        SinusoidalEnvelope.FADE_OUT, SinusoidalEnvelope.FLAT)
SINUSOIDAL_MODES = (SinusoidalMode.LINEAR, SinusoidalMode.CIRCULAR)

MAX_CYCLES = 1000
MAX_POINTS = 400000
MAX_HARMONICS = 24


@dataclass(frozen=True)
class SinusoidalParams:
    """Settings of one sinusoidal wave."""
    cycles: int = 24                  # full oscillations along the wave (or around the ring)
    amplitude: float = 0.6            # 0.01-1.0, fraction of the available height / ring width
    compression: float = 0.0          # -1.0 (squeezed to the ends) .. 1.0 (squeezed to the centre)
    shape: str = SinusoidalShape.SINE
    roundness: float = 0.5            # 0.0 sharp peaks .. 1.0 fully rounded peaks
    envelope: str = SinusoidalEnvelope.AUDIO
    line_width: float = 2.0           # points
    inner_radius: float = 0.35        # circular only, fraction of the canvas half-size
    outer_radius: float = 0.85        # circular only

    def __post_init__(self) -> None:
        if not 1 <= self.cycles <= MAX_CYCLES:
            raise ValueError(f"cycles must be between 1 and {MAX_CYCLES}.")
        if not 0.01 <= self.amplitude <= 1.0:
            raise ValueError("amplitude must be between 0.01 and 1.0.")
        if not -1.0 <= self.compression <= 1.0:
            raise ValueError("compression must be between -1.0 and 1.0.")
        if self.shape not in SINUSOIDAL_SHAPES:
            raise ValueError("shape must be one of: " + ", ".join(SINUSOIDAL_SHAPES) + ".")
        if not 0.0 <= self.roundness <= 1.0:
            raise ValueError("roundness must be between 0.0 and 1.0.")
        if self.envelope not in SINUSOIDAL_ENVELOPES:
            raise ValueError("envelope must be one of: " + ", ".join(SINUSOIDAL_ENVELOPES) + ".")
        if not 0.25 <= self.line_width <= 32.0:
            raise ValueError("line_width must be between 0.25 and 32.")
        if not 0.05 <= self.inner_radius < self.outer_radius <= 0.98:
            raise ValueError("radii must satisfy 0.05 <= inner_radius < outer_radius <= 0.98.")
        if self.outer_radius - self.inner_radius < 0.02:
            raise ValueError("outer_radius must exceed inner_radius by at least 0.02.")

    @classmethod
    def from_mapping(cls, values: "Mapping[str, object] | SinusoidalParams | None") -> "SinusoidalParams":
        """Build from a dict (unknown keys ignored, missing keys defaulted)."""
        if isinstance(values, cls):
            return values
        values = dict(values or {})
        known = {f.name: f.type for f in fields(cls)}
        clean = {}
        for key, value in values.items():
            if key not in known:
                continue
            clean[key] = int(value) if key == "cycles" else (str(value) if key in ("shape", "envelope") else float(value))
        return cls(**clean)


# ---------------------------------------------------------------------------
# Pure signal generation
# ---------------------------------------------------------------------------
def warp_phase(t: np.ndarray, compression: float) -> np.ndarray:
    """Remap 0..1 positions so cycles bunch toward the centre (+) or the ends (-)."""
    if compression == 0.0:
        return t
    exponent = 2.0 ** (-2.0 * compression)
    s = 2.0 * t - 1.0
    return 0.5 + 0.5 * np.sign(s) * np.abs(s) ** exponent


def base_wave(theta: np.ndarray, shape: str, roundness: float) -> np.ndarray:
    """Return a -1..1 wave for phase ``theta`` (radians). Roundness 1 gives a pure sine."""
    if shape == SinusoidalShape.SINE:
        # Blend sine with a triangle: 0 pointed peaks, 1 fully rounded.
        triangle = (2.0 / np.pi) * np.arcsin(np.sin(theta))
        return roundness * np.sin(theta) + (1.0 - roundness) * triangle
    harmonics = 1 + int(round((1.0 - roundness) * (MAX_HARMONICS - 1)))
    wave = np.zeros_like(theta)
    if shape == SinusoidalShape.SAWTOOTH:
        for n in range(1, harmonics + 1):
            wave += ((-1) ** (n + 1)) * np.sin(n * theta) / n
    elif shape == SinusoidalShape.SQUARE:
        for n in range(1, 2 * harmonics, 2):
            wave += np.sin(n * theta) / n
    else:  # triangle
        for k in range(harmonics):
            n = 2 * k + 1
            wave += ((-1) ** k) * np.sin(n * theta) / (n * n)
    peak = float(np.max(np.abs(wave)))
    return wave / peak if peak > 0 else wave


def levels_from_samples(samples: np.ndarray, count: int = 512) -> np.ndarray:
    """Loudness profile (0.05..1) of raw samples, used by the audio envelope."""
    samples = np.abs(np.asarray(samples, dtype=np.float32))
    if samples.size == 0:
        return np.ones(1, dtype=np.float32)
    chunks = np.array_split(samples, min(count, samples.size))
    levels = np.array([chunk.max() if chunk.size else 0.0 for chunk in chunks], dtype=np.float32)
    peak = float(levels.max())
    return normalize_levels(levels / peak if peak > 0 else levels)


def normalize_levels(levels: np.ndarray) -> np.ndarray:
    """Clamp a loudness profile to 0.05..1 with light smoothing."""
    levels = np.clip(np.asarray(levels, dtype=np.float32), 0.0, 1.0)
    if levels.size >= 5:
        levels = np.convolve(np.pad(levels, 2, mode="edge"), np.ones(5, dtype=np.float32) / 5.0, mode="valid")
    return np.clip(levels, 0.05, 1.0)


def _smooth(levels: np.ndarray, window: int) -> np.ndarray:
    """Moving average with edge padding (odd ``window``)."""
    window = max(1, window | 1)
    if window == 1 or levels.size < 3:
        return levels
    window = min(window, (levels.size // 2) * 2 - 1) or 1
    half = window // 2
    padded = np.pad(levels, half, mode="edge")
    return np.convolve(padded, np.ones(window, dtype=np.float32) / window, mode="valid")


def envelope_values(t: np.ndarray, envelope: str, levels: np.ndarray | None = None) -> np.ndarray:
    """Amplitude multiplier (0..1) at positions ``t``.

    Every envelope except Flat is driven by the audio ``levels``; the shaped ones
    (Bell, Edges, Fades) multiply a position-based curve onto the audio.
    """
    if envelope == SinusoidalEnvelope.FLAT:
        return np.ones_like(t)
    base = np.ones(1, dtype=np.float32) if levels is None or len(levels) < 2 else np.asarray(levels, dtype=np.float32)
    if envelope == SinusoidalEnvelope.SOFT:
        base = np.clip(_smooth(base, max(5, base.size // 12)) ** 0.6, 0.05, 1.0)
    elif envelope == SinusoidalEnvelope.SHARP:
        low, high = float(base.min()), float(base.max())
        span = high - low
        base = np.clip(((base - low) / span if span > 1e-6 else base) ** 2.0, 0.03, 1.0)
    audio = np.interp(t, np.linspace(0.0, 1.0, base.size), base) if base.size > 1 else np.ones_like(t)
    if envelope == SinusoidalEnvelope.BELL:
        return audio * np.sin(np.pi * t) ** 1.5
    if envelope == SinusoidalEnvelope.EDGES:
        return audio * np.abs(2.0 * t - 1.0)
    if envelope == SinusoidalEnvelope.FADE_IN:
        return audio * t
    if envelope == SinusoidalEnvelope.FADE_OUT:
        return audio * (1.0 - t)
    return audio


def point_count(params: SinusoidalParams) -> int:
    """Enough points that every cycle is drawn smoothly, within sane limits."""
    density = 1.0 + 6.0 * abs(params.compression)  # compression bunches cycles together
    return int(min(MAX_POINTS, max(1000, params.cycles * 48 * density)))


def compute_signal(params: SinusoidalParams, levels: np.ndarray | None = None):
    """Return ``(t, signal)``: positions 0..1 and the enveloped wave (-1..1 times amplitude)."""
    t = np.linspace(0.0, 1.0, point_count(params))
    theta = TWO_PI * params.cycles * warp_phase(t, params.compression)
    wave = base_wave(theta, params.shape, params.roundness)
    return t, params.amplitude * envelope_values(t, params.envelope, levels) * wave


def linear_points(params: SinusoidalParams, levels: np.ndarray | None = None):
    """Return ``(points Nx2, t, signal)`` with x in 0..1 and y in -1..1."""
    t, signal = compute_signal(params, levels)
    return np.column_stack((t, signal)), t, signal


def circular_points(params: SinusoidalParams, levels: np.ndarray | None = None, rotation: float = 0.0):
    """Return ``(points Nx2, t, signal)`` on a ring between inner and outer radius (closed loop)."""
    t, signal = compute_signal(params, levels)
    middle = (params.inner_radius + params.outer_radius) / 2.0
    half_width = (params.outer_radius - params.inner_radius) / 2.0
    radii = np.clip(middle + half_width * signal, 0.02, 0.99)
    angles = TWO_PI * t + rotation - np.pi / 2.0
    return np.column_stack((radii * np.cos(angles), radii * np.sin(angles))), t, signal


# ---------------------------------------------------------------------------
# Drawing
# ---------------------------------------------------------------------------
def draw_sinusoidal(ax, params: SinusoidalParams, mode: str, *, levels=None, color_map=None,
                    solid_color="#ffffff", horizontal_gradient=True, rotation: float = 0.0) -> None:
    """Draw the wave on ``ax`` (axes limits are set here). ``color_map=None`` means solid colour."""
    from matplotlib.collections import LineCollection

    if mode == SinusoidalMode.CIRCULAR:
        points, t, signal = circular_points(params, levels, rotation)
        ax.set_xlim(-1.0, 1.0)
        ax.set_ylim(-1.0, 1.0)
        ax.set_aspect("equal", adjustable="box")
    else:
        points, t, signal = linear_points(params, levels)
        ax.set_xlim(0.0, 1.0)
        ax.set_ylim(-1.05, 1.05)
    segments = np.stack((points[:-1], points[1:]), axis=1)
    if color_map is None:
        colors = solid_color
    else:
        values = t[:-1] if horizontal_gradient else np.clip(np.abs(signal[:-1]) / params.amplitude, 0.0, 1.0)
        colors = color_map(values)
    ax.add_collection(LineCollection(segments, colors=colors, linewidths=params.line_width,
                                     capstyle="round", joinstyle="round", antialiased=True))
