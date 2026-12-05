"""Help text and formatting for the Audio-SWARM command-line interface."""
from __future__ import annotations

import argparse

from app.core.options import GEOMETRIES, MAX_TILE_COLUMNS
from app.core.settings import DEFAULT_GRADIENT
from app.core.sinusoidal import SINUSOIDAL_ENVELOPES, SINUSOIDAL_SHAPES


class HelpFormatter(argparse.ArgumentDefaultsHelpFormatter, argparse.RawDescriptionHelpFormatter):
    """Keep examples readable and show useful defaults beside option descriptions.

    Defaults that carry no information (flags that are simply off, options with no
    value, multi-value defaults described in the help text) are not appended.
    """

    def _get_help_string(self, action):
        if action.default is None or action.default is False or isinstance(action.default, (tuple, list)):
            return action.help
        return super()._get_help_string(action)


MAIN_DESCRIPTION = (
    "Render waveform and circular audio visualisations, embed artwork into audio "
    "files, or list the languages available to the command-line interface.\n\n"
    "Audio-SWARM's CLI uses the same processing core as the desktop application. "
    "It does not start the graphical interface."
)

MAIN_EPILOG = """Examples:
  Render a waveform:
    python3 -m app.cli waveform song.mp3

  Render a waveform with a custom gradient:
    python3 -m app.cli waveform song.mp3 --colors "#00FF00,#FFFF00,#FF0000"

  Render every supported audio file in a folder:
    python3 -m app.cli waveform ./Music

  Render a circular spectrum:
    python3 -m app.cli circular song.mp3 --mode spectrum

  Render a sinusoidal wave (linear or circular):
    python3 -m app.cli sinusoidal song.mp3 --wave-mode circular --cycles 60

  Embed artwork into tracks in a folder:
    python3 -m app.cli artwork ./Album

  List available interface languages:
    python3 -m app.cli languages

For all options available to a command, run:
  python3 -m app.cli COMMAND --help

For example: python3 -m app.cli waveform --help
"""

COMMAND_HELP = {
    "waveform": "Render bar waveform images from an audio file or a folder of audio files.",
    "circular": "Render circular waveform, spectrum, minimal, or sinusoidal visualisations.",
    "sinusoidal": (
        "Render a sinusoidal wave image, either linear (Sound Wave Maker style) or "
        "circular, with adjustable cycles, amplitude, compression, shape, roundness, "
        "envelope and line width."
    ),
    "artwork": (
        "Embed artwork into audio tracks in a folder. Audio files and images are "
        "paired in case-insensitive alphabetical order; only available one-to-one "
        "pairs are processed."
    ),
    "languages": "List the language codes and names available to the CLI.",
}

COMMAND_EPILOG = {
    "waveform": "Examples:\n  python3 -m app.cli waveform song.mp3\n  python3 -m app.cli waveform ./Music --format WEBP\n  python3 -m app.cli waveform song.mp3 --colors \"#00FF00,#FFFF00,#FF0000\"\n",
    "circular": "Examples:\n  python3 -m app.cli circular song.mp3\n  python3 -m app.cli circular song.mp3 --mode spectrum\n  python3 -m app.cli circular ./Music --mode minimal\n",
    "sinusoidal": (
        "Examples:\n  python3 -m app.cli sinusoidal song.mp3\n"
        "  python3 -m app.cli sinusoidal song.mp3 --wave-shape sawtooth --roundness 0.2 --cycles 40\n"
        "  python3 -m app.cli sinusoidal song.mp3 --wave-mode circular --inner-radius 0.4 --outer-radius 0.9\n"
        "  python3 -m app.cli sinusoidal ./Music --compression 0.6 --envelope bell --format WEBP\n"
    ),
    "artwork": "Example:\n  python3 -m app.cli artwork ./Album\n\nThe folder must contain audio files and supported artwork images. Files are paired by sorted filename order.\n",
    "languages": "Example:\n  python3 -m app.cli languages\n",
}

OPTION_HELP = {
    "lang": "Language code used for CLI messages. Use the 'languages' command to list available codes.",
    "quiet": "Suppress routine progress messages; errors and the final batch summary are still printed.",
    "source_render": "Path to one audio file or a folder containing audio files. Folder processing includes supported audio files discovered by Audio-SWARM.",
    "source_artwork": "Folder containing audio tracks and artwork images to pair by sorted filename order.",
    "width": "Output image width in pixels (waveform only; circular images have a fixed size).",
    "height": "Output image height in pixels (waveform only; circular images have a fixed size).",
    "dpi": "Image rendering resolution in dots per inch.",
    "bars": "Number of waveform bars. Higher values produce more, narrower bars.",
    "slices": "Number of slices used to draw segmented waveform elements and gradients.",
    "format": "Standalone image format: PNG, JPG, WEBP, SVG, or PDF. PNG and JPG can also be embedded as audio artwork.",
    "background_image": "Optional image to draw behind the waveform. Supported placement is controlled by --background-fit.",
    "background_fit": "How the background image is placed: 'fill' scales to cover the canvas and crops; 'tile' repeats whole tiles.",
    "tile_columns": f"Number of background-image tiles across the canvas, 1-{MAX_TILE_COLUMNS}. Used with --background-fit tile.",
    "tile_spacing": "Gap between background tiles, as a percentage of tile width (0-50).",
    "tile_opacity": "Background tile opacity, from fully transparent (0) to fully opaque (100).",
    "tile_keep_proportions": "Keep the image proportions and center the tile pattern, leaving margins when needed, instead of fitting rows exactly.",
    "geometry": "Waveform bar shape: " + ", ".join(GEOMETRIES) + ".",
    "direction": "Direction in which the gradient colours progress: horizontal or vertical.",
    "colors": "Comma-separated #RRGGBB gradient colour stops, in order. Example: '#00FF00,#FFFF00,#FF0000'. Default: " + ",".join(DEFAULT_GRADIENT) + ".",
    "solid": "Use only the first colour from --colors instead of the full gradient.",
    "reverse": "Reverse the order of the gradient colours.",
    "background": "Canvas background colour in #RRGGBB format. Used when the background is not transparent.",
    "transparent": "Use a transparent canvas where supported. JPG cannot contain transparency.",
    "image_only": "Generate standalone images without embedding artwork into the audio files.",
    "discard_image": "Remove the standalone image after successful artwork embedding. Has no effect when --image-only is used.",
    "mode": "Circular visualisation mode: waveform, spectrum, minimal, or sinusoidal.",
    "wave_mode": "Where the sinusoidal wave is drawn: 'linear' (width x height image) or 'circular' (square ring).",
    "cycles": "Number of full oscillations along the wave, or around the ring (1-1000).",
    "amplitude": "Wave height as a fraction of the available space, 0.01-1.0.",
    "compression": "Squeeze the oscillations toward the centre (positive, up to 1.0) or toward the ends (negative, down to -1.0). 0 is uniform.",
    "wave_shape": "Base wave shape: " + ", ".join(SINUSOIDAL_SHAPES) + ".",
    "roundness": "Peak roundness from 0.0 (sharp, sawtooth-like) to 1.0 (fully rounded). Default 0.5.",
    "envelope": "Amplitude envelope along the wave: " + ", ".join(SINUSOIDAL_ENVELOPES) + ". All but 'flat' follow the loudness of the track; 'flat' keeps a constant amplitude.",
    "line_width": "Wave line width in points (0.25-32).",
    "inner_radius": "Circular only: inner edge of the ring, as a fraction of the canvas half-size (0.05-0.97).",
    "outer_radius": "Circular only: outer edge of the ring, as a fraction of the canvas half-size (up to 0.98).",
    "size": "Circular only: square image size in pixels.",
    "rotation": "Circular only: rotation of the wave in degrees.",
}

GLOBAL_HELP = {
    "lang": OPTION_HELP["lang"],
    "quiet": OPTION_HELP["quiet"],
}
