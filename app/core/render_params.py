"""Resolved, immutable render parameters consumed by the drawing routines.

The renderer used to read its inputs by *widget name* (``format_menu``,
``width_val``, ...). ``RenderParams`` replaces that with a typed object built
from ``WaveformSettings`` so the drawing code has no knowledge of any front end.
"""
from __future__ import annotations

from dataclasses import dataclass, replace

from .options import CircularMode, normalize_direction, normalize_geometry
from .sinusoidal import SinusoidalParams


@dataclass(frozen=True)
class RenderParams:
    output_format: str = "PNG"
    width: int = 1920
    height: int = 1080
    dpi: int = 100
    bars: int = 160
    slices: int = 64
    transparent: bool = False
    background_color: str = "#000000"
    background_image: str = ""
    background_fit: str = "fill"
    tile_columns: int = 8
    tile_spacing: int = 0
    tile_opacity: int = 100
    tile_exact: bool = True
    solid_color_mode: bool = False
    # Colour stops after any reverse-gradient handling done while resolving.
    color_nodes: tuple = ()
    reverse_color_map: bool = False
    gradient_direction: str = "Vertical"
    geometry: str = "Rectangle"
    keep_standalone_image: bool = True
    generate_image_only: bool = False
    circular_mode: str = CircularMode.WAVEFORM
    circular_size: int = 2000
    circular_rotation: int = 0
    circular_inner_radius: float = 0.38
    circular_inward: bool = False
    circular_outward: bool = True
    radial_spectrum_inner_radius: float = 0.38
    radial_spectrum_inward: bool = False
    radial_spectrum_outward: bool = True
    radial_spectrum_bins: int = 180
    radial_spectrum_sensitivity: float = 2.0
    minimal_wave_base_radius: float = 0.58
    minimal_wave_amplitude: float = 0.25
    minimal_wave_line_width: float = 2.0
    # Sinusoidal renderer: ``sinusoidal_linear`` replaces the bars of Sound Wave Maker
    # when set; ``sinusoidal_circular`` configures the circular "sinusoidal" mode.
    sinusoidal_linear: SinusoidalParams | None = None
    sinusoidal_circular: SinusoidalParams = SinusoidalParams()

    # Keys a caller may place in ``WaveformSettings.extra`` for circular output.
    _EXTRA_KEYS = (
        "circular_size", "circular_mode", "circular_rotation", "circular_inner_radius",
        "circular_inward", "circular_outward", "radial_spectrum_inner_radius",
        "radial_spectrum_inward", "radial_spectrum_outward", "radial_spectrum_bins",
        "radial_spectrum_sensitivity", "minimal_wave_base_radius", "minimal_wave_amplitude",
        "minimal_wave_line_width",
    )
    # Preview renders additionally let ``extra`` override these basic fields
    # (original behaviour of the preview settings dictionary).
    _PREVIEW_OVERRIDES = {
        "format": "output_format", "target_dpi": "dpi", "is_transparent": "transparent",
        "bg_solid_color": "background_color", "is_solid_color_mode": "solid_color_mode",
        "color_nodes": "color_nodes", "reverse_color_map": "reverse_color_map",
        "gradient_direction": "gradient_direction", "peak_geometry_shape": "geometry",
        "num_bars": "bars", "circular_mode": "circular_mode",
    }

    @classmethod
    def from_settings(cls, settings, *, preview: bool = False, circular_mode: str | None = None) -> "RenderParams":
        """Resolve ``settings`` (a ``WaveformSettings`` or duck-typed equivalent)."""
        extra = dict(getattr(settings, "extra", {}) or {})
        solid_mode = bool(getattr(settings, "solid_color_mode", False))
        reverse = bool(getattr(settings, "reverse_gradient", False))
        stops = list(getattr(settings, "gradient_stops", ()) or (getattr(settings, "solid_color", "#ffffff"),))
        if reverse and not solid_mode:
            stops.reverse()
        width = getattr(settings, "width", 1920)
        values = dict(
            output_format=getattr(settings, "output_format", "PNG"),
            width=width,
            height=getattr(settings, "height", 1080),
            dpi=getattr(settings, "dpi", 100),
            bars=getattr(settings, "bars", 160),
            slices=getattr(settings, "slices", 64),
            transparent=getattr(settings, "transparent", False),
            background_color=getattr(settings, "background_color", "#000000"),
            background_image=str(getattr(settings, "background_image", None) or ""),
            background_fit=getattr(settings, "background_fit", "fill"),
            tile_columns=getattr(settings, "tile_columns", 8),
            tile_spacing=getattr(settings, "tile_spacing", 0),
            tile_opacity=getattr(settings, "tile_opacity", 100),
            tile_exact=getattr(settings, "tile_exact", True),
            solid_color_mode=solid_mode,
            color_nodes=tuple(stops),
            reverse_color_map=reverse,
            gradient_direction=getattr(settings, "gradient_direction", "Vertical"),
            geometry=getattr(settings, "geometry", "Rectangle"),
            keep_standalone_image=getattr(settings, "keep_standalone_image", True),
            generate_image_only=getattr(settings, "generate_image_only", False),
            circular_size=extra.get("circular_size", getattr(settings, "width", 2000)),
        )
        defaults = cls()
        for key in cls._EXTRA_KEYS:
            if key != "circular_size":
                values[key] = extra.get(key, getattr(defaults, key))
        if preview:
            # Previews always keep their standalone image and let ``extra`` override basics.
            values["keep_standalone_image"] = True
            for legacy_key, field_name in cls._PREVIEW_OVERRIDES.items():
                if legacy_key in extra:
                    value = extra[legacy_key]
                    values[field_name] = tuple(value) if field_name == "color_nodes" else value
        else:
            values["circular_mode"] = extra.get("circular_mode", CircularMode.WAVEFORM)
        if circular_mode is not None:
            values["circular_mode"] = circular_mode
        if extra.get("sinusoidal_linear"):
            values["sinusoidal_linear"] = SinusoidalParams.from_mapping(extra["sinusoidal_linear"])
        if extra.get("sinusoidal_circular"):
            values["sinusoidal_circular"] = SinusoidalParams.from_mapping(extra["sinusoidal_circular"])
        values["gradient_direction"] = normalize_direction(values["gradient_direction"])
        values["geometry"] = normalize_geometry(values["geometry"])
        return cls(**values)

    def with_circular_mode(self, mode: str) -> "RenderParams":
        return replace(self, circular_mode=mode)
