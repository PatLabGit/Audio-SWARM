"""Typed data models and configuration for Audio-SWARM processing."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Literal

from .options import BACKDROP_FITS, MAX_TILE_COLUMNS, OUTPUT_FORMATS, Geometry

ProgressCallback = Callable[[str, int, int], None]
LogCallback = Callable[[str], None]
CancelCallback = Callable[[], bool]
AudioFormat = Literal["PNG", "JPG", "WEBP", "SVG", "PDF"]


@dataclass(frozen=True)
class WaveformSettings:
    """Options required to render a waveform without any GUI dependencies."""
    width: int = 1920
    height: int = 1080
    dpi: int = 100
    bars: int = 160
    output_format: AudioFormat = "PNG"
    transparent: bool = False
    background_color: str = "#000000"
    solid_color_mode: bool = False
    solid_color: str = "#ffffff"
    gradient_stops: tuple[str, ...] = ("#00d4ff", "#7b2cff", "#ff2d95")
    reverse_gradient: bool = False
    geometry: str = Geometry.RECTANGLE          # one of options.GEOMETRIES
    gradient_direction: str = "vertical"       # "horizontal" / "vertical", any case
    slices: int = 64
    keep_standalone_image: bool = True
    generate_image_only: bool = False
    background_image: str | None = None         # optional picture drawn behind the waveform (any format)
    background_fit: str = "fill"                # "fill" (crop) or "tile" (pattern of whole tiles)
    tile_columns: int = 8                       # tiles across (rows follow from the picture's proportions)
    tile_spacing: int = 0                       # gap between tiles, percent of the tile width
    tile_opacity: int = 100                     # pattern opacity in percent
    tile_exact: bool = True                     # True: rows fill the height exactly; False: keep proportions, centered
    extra: dict[str, object] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.width < 1 or self.height < 1 or self.dpi < 1:
            raise ValueError("Width, height, and DPI must be positive integers.")
        if self.bars < 1:
            raise ValueError("bars must be a positive integer.")
        if self.slices < 1:
            raise ValueError("slices must be a positive integer.")
        if self.output_format not in OUTPUT_FORMATS:
            raise ValueError("output_format must be one of: " + ", ".join(OUTPUT_FORMATS) + ".")
        if self.background_fit not in BACKDROP_FITS:
            raise ValueError("background_fit must be one of: " + ", ".join(BACKDROP_FITS) + ".")
        if not 1 <= self.tile_columns <= MAX_TILE_COLUMNS:
            raise ValueError(f"tile_columns must be between 1 and {MAX_TILE_COLUMNS}.")
        if not 0 <= self.tile_spacing <= 50:
            raise ValueError("tile_spacing must be between 0 and 50 (percent of the tile width).")
        if not 0 <= self.tile_opacity <= 100:
            raise ValueError("tile_opacity must be between 0 and 100.")


@dataclass(frozen=True)
class ArtworkSettings:
    """Options for artwork preparation and audio metadata embedding."""
    resize: bool = False
    width: int = 1000
    height: int = 1000
    preserve_aspect: bool = True
    output_format: AudioFormat = "PNG"
    jpeg_quality: int = 95
    transparent: bool = False
    background_color: str = "#404040"

    def __post_init__(self) -> None:
        if self.width < 1 or self.height < 1:
            raise ValueError("Artwork dimensions must be positive integers.")
        if self.output_format not in ("PNG", "JPG"):
            raise ValueError("output_format must be 'PNG' or 'JPG'.")
        if not 1 <= self.jpeg_quality <= 100:
            raise ValueError("jpeg_quality must be between 1 and 100.")


@dataclass(frozen=True)
class ProcessingResult:
    """Outcome for one processed file."""
    source: Path
    output: Path | None
    success: bool
    message: str


@dataclass(frozen=True)
class BatchResult:
    """Summary of a batch processing operation."""
    results: tuple[ProcessingResult, ...]
    cancelled: bool = False

    @property
    def succeeded(self) -> int:
        """Return the number of successful files."""
        return sum(result.success for result in self.results)

    @property
    def failed(self) -> int:
        """Return the number of failed files."""
        return sum(not result.success for result in self.results)
