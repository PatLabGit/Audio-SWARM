"""Option values shared by the core and every front end.

These are the single source of truth for strings that used to be duplicated
between GUI widgets (radio buttons, combo boxes) and the renderer. The values
are unchanged from the original application, so saved settings and existing
code keep working. They are never translated: only display labels are.
"""
from __future__ import annotations


class Geometry:
    """Waveform bar shapes."""
    RECTANGLE = "Rectangle"
    CAPSULE = "Capsule"
    LOLLIPOP = "Lollipop"
    SPIKE = "Spike"
    ARROW_SPEAR = "ArrowSpear"


GEOMETRIES = (Geometry.RECTANGLE, Geometry.CAPSULE, Geometry.LOLLIPOP, Geometry.SPIKE, Geometry.ARROW_SPEAR)


class Direction:
    """Gradient colour flow."""
    HORIZONTAL = "Horizontal"
    VERTICAL = "Vertical"


class CircularMode:
    """Circular visualisation modes."""
    WAVEFORM = "waveform"
    SPECTRUM = "spectrum"
    MINIMAL = "minimal"
    SINUSOIDAL = "sinusoidal"


CIRCULAR_MODES = (CircularMode.WAVEFORM, CircularMode.SPECTRUM, CircularMode.MINIMAL, CircularMode.SINUSOIDAL)


class BackdropFit:
    """How the backdrop picture is placed behind the waveform."""
    FILL = "fill"    # scaled to cover the canvas, centered crop
    TILE = "tile"    # repeated pattern of whole tiles


BACKDROP_FITS = (BackdropFit.FILL, BackdropFit.TILE)
MAX_TILE_COLUMNS = 40


class OutputFormat:
    """Image formats the renderers can write."""
    PNG = "PNG"
    JPG = "JPG"
    WEBP = "WEBP"
    SVG = "SVG"
    PDF = "PDF"


OUTPUT_FORMATS = (OutputFormat.PNG, OutputFormat.JPG, OutputFormat.WEBP, OutputFormat.SVG, OutputFormat.PDF)
# Formats that can be embedded directly as audio cover art. Every other format is
# written as the standalone image and a PNG copy is used for embedding.
EMBEDDABLE_FORMATS = (OutputFormat.PNG, OutputFormat.JPG)
# JPEG has no alpha channel; every other format can be transparent.
OPAQUE_ONLY_FORMATS = (OutputFormat.JPG,)
_EXTENSIONS = {OutputFormat.PNG: "png", OutputFormat.JPG: "jpg", OutputFormat.WEBP: "webp",
               OutputFormat.SVG: "svg", OutputFormat.PDF: "pdf"}


def image_extension(output_format: object) -> str:
    """File extension (no dot) for ``output_format``; unknown values mean PNG."""
    return _EXTENSIONS.get(str(output_format).upper(), "png")


def normalize_geometry(value: object) -> str:
    """Return a known geometry; legacy labels (for example "Standard Classic Bars") mean Rectangle."""
    return value if value in GEOMETRIES else Geometry.RECTANGLE


def normalize_direction(value: object) -> str:
    """Return ``Direction.HORIZONTAL`` for anything starting with "h" (any case), else vertical."""
    return Direction.HORIZONTAL if str(value).strip().lower().startswith("h") else Direction.VERTICAL
