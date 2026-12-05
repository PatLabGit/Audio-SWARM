"""Backdrop picture handling: fill (centered crop) or a pattern of whole tiles.

The tile layout is a pure function so the renderer and any front end (for the
"columns x rows" readout) always agree. Tiles are never cut: the horizontal tile
size is derived from the column count so the columns fill the canvas exactly, and
rows are rounded to a whole number.
"""
from __future__ import annotations

from typing import NamedTuple

import numpy as np

from .options import BackdropFit

MAX_PIXELS = 6000  # longest side of the generated backdrop picture


class TileLayout(NamedTuple):
    columns: int
    rows: int
    tile_width: float
    tile_height: float
    gap: float          # space between tiles (same horizontally and vertically)
    offset_x: float     # margin left of the pattern (only non-zero when proportions are kept)
    offset_y: float


def tile_layout(canvas_w: float, canvas_h: float, image_w: float, image_h: float,
                columns: int, spacing_percent: float = 0.0, exact: bool = True) -> TileLayout:
    """Place ``columns`` whole tiles across the canvas.

    ``spacing_percent`` is the gap as a percentage of the tile width.
    ``exact=True``: the row count is rounded and the tile height is adjusted by the
    few percent needed so rows fill the canvas height (no margin).
    ``exact=False``: tiles keep the picture's proportions, the row count is rounded
    down and the pattern is centered, leaving a margin that shows the backdrop colour.
    """
    columns = max(1, int(columns))
    spacing = max(0.0, float(spacing_percent)) / 100.0
    aspect = image_h / image_w if image_w > 0 else 1.0
    tile_w = canvas_w / (columns + spacing * (columns - 1))
    gap = spacing * tile_w
    tile_h = tile_w * aspect

    if exact:
        rows = max(1, int(round((canvas_h + gap) / (tile_h + gap))))
        tile_h = (canvas_h - (rows - 1) * gap) / rows
        if tile_h < 1:                       # gaps too large for this many rows
            rows = max(1, int((canvas_h + gap) // (1 + gap)))
            tile_h = max(1.0, (canvas_h - (rows - 1) * gap) / rows)
        return TileLayout(columns, rows, tile_w, tile_h, gap, 0.0, 0.0)

    if tile_h > canvas_h:                    # one row would be cut: shrink the tile uniformly
        scale = canvas_h / tile_h
        tile_w, tile_h, gap = tile_w * scale, canvas_h, gap * scale
    rows = max(1, int((canvas_h + gap) // (tile_h + gap)))
    total_w = columns * tile_w + (columns - 1) * gap
    total_h = rows * tile_h + (rows - 1) * gap
    return TileLayout(columns, rows, tile_w, tile_h, gap, (canvas_w - total_w) / 2, (canvas_h - total_h) / 2)


def _target_size(width_px: float, height_px: float) -> tuple[int, int]:
    target = (max(1, int(round(width_px))), max(1, int(round(height_px))))
    scale = min(1.0, MAX_PIXELS / max(target))
    return max(1, int(target[0] * scale)), max(1, int(target[1] * scale))


def build_background(params, width_px: float, height_px: float):
    """Return ``(RGBA array, None)`` for ``params.background_image`` or ``(None, error)``.

    ``(None, None)`` means no backdrop picture was requested. An unreadable file
    returns the error text so the caller can fall back to the backdrop colour.
    """
    if not params.background_image:
        return None, None
    try:
        from PIL import Image, ImageOps
        with Image.open(params.background_image) as source:
            picture = ImageOps.exif_transpose(source).convert("RGBA")
        target = _target_size(width_px, height_px)
        if params.background_fit != BackdropFit.TILE:
            return np.asarray(ImageOps.fit(picture, target, Image.LANCZOS)), None

        layout = tile_layout(target[0], target[1], picture.width, picture.height,
                             params.tile_columns, params.tile_spacing, params.tile_exact)
        tile = picture
        opacity = max(0, min(100, int(params.tile_opacity)))
        if opacity < 100:
            alpha = tile.getchannel("A").point(lambda value: value * opacity // 100)
            tile = tile.copy()
            tile.putalpha(alpha)
        canvas = Image.new("RGBA", target, (0, 0, 0, 0))
        resized: dict[tuple[int, int], Image.Image] = {}
        for row in range(layout.rows):
            top = layout.offset_y + row * (layout.tile_height + layout.gap)
            y0, y1 = int(round(top)), int(round(top + layout.tile_height))
            for column in range(layout.columns):
                left = layout.offset_x + column * (layout.tile_width + layout.gap)
                x0, x1 = int(round(left)), int(round(left + layout.tile_width))
                size = (max(1, x1 - x0), max(1, y1 - y0))
                if size not in resized:      # neighbouring tiles differ by at most 1 px
                    resized[size] = tile.resize(size, Image.LANCZOS)
                canvas.paste(resized[size], (x0, y0))
        return np.asarray(canvas), None
    except Exception as exc:  # unreadable/missing file: fall back to the backdrop colour
        return None, str(exc)
