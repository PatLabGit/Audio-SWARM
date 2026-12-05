#!/usr/bin/env python3
"""Command-line front end for Audio-SWARM."""
from __future__ import annotations

import argparse
import sys
from dataclasses import replace

from app.cli_help import (
    COMMAND_EPILOG,
    COMMAND_HELP,
    GLOBAL_HELP,
    HelpFormatter,
    MAIN_DESCRIPTION,
    MAIN_EPILOG,
    OPTION_HELP,
)
from app.core.engine import ProcessingEngine
from app.core.i18n import Translator
from app.core.models import ArtworkSettings, BatchResult, WaveformSettings
from app.core.options import (
    BACKDROP_FITS,
    CIRCULAR_MODES,
    GEOMETRIES,
    OUTPUT_FORMATS,
    CircularMode,
    Direction,
    Geometry,
)
from app.core.paths import AppPaths
from app.core.sinusoidal import (
    SINUSOIDAL_ENVELOPES,
    SINUSOIDAL_MODES,
    SINUSOIDAL_SHAPES,
    SinusoidalEnvelope,
    SinusoidalMode,
    SinusoidalParams,
    SinusoidalShape,
)
from app.core.settings import DEFAULT_GRADIENT, is_hex_color


def _colors(value: str) -> tuple[str, ...]:
    stops = tuple(part.strip() for part in value.split(",") if part.strip())
    if not stops or not all(is_hex_color(stop) for stop in stops):
        raise argparse.ArgumentTypeError("colors must be comma-separated #RRGGBB values")
    return stops


def _add_render_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("source", help=OPTION_HELP["source_render"])
    parser.add_argument("--width", type=int, default=1920, help=OPTION_HELP["width"])
    parser.add_argument("--height", type=int, default=1080, help=OPTION_HELP["height"])
    parser.add_argument("--dpi", type=int, default=100, help=OPTION_HELP["dpi"])
    parser.add_argument("--bars", type=int, default=135, help=OPTION_HELP["bars"])
    parser.add_argument("--slices", type=int, default=25, help=OPTION_HELP["slices"])
    parser.add_argument(
        "--format", type=str.upper, choices=OUTPUT_FORMATS, default="PNG",
        help=OPTION_HELP["format"],
    )
    parser.add_argument("--background-image", help=OPTION_HELP["background_image"])
    parser.add_argument(
        "--background-fit", choices=BACKDROP_FITS, default="fill",
        help=OPTION_HELP["background_fit"],
    )
    parser.add_argument("--tile-columns", type=int, default=8, help=OPTION_HELP["tile_columns"])
    parser.add_argument("--tile-spacing", type=int, default=0, help=OPTION_HELP["tile_spacing"])
    parser.add_argument("--tile-opacity", type=int, default=100, help=OPTION_HELP["tile_opacity"])
    parser.add_argument(
        "--tile-keep-proportions", action="store_true",
        help=OPTION_HELP["tile_keep_proportions"],
    )
    parser.add_argument("--geometry", choices=GEOMETRIES, default=Geometry.RECTANGLE, help=OPTION_HELP["geometry"])
    parser.add_argument(
        "--direction", choices=(Direction.HORIZONTAL, Direction.VERTICAL),
        default=Direction.HORIZONTAL, help=OPTION_HELP["direction"],
    )
    parser.add_argument("--colors", type=_colors, default=DEFAULT_GRADIENT, help=OPTION_HELP["colors"])
    parser.add_argument("--solid", action="store_true", help=OPTION_HELP["solid"])
    parser.add_argument("--reverse", action="store_true", help=OPTION_HELP["reverse"])
    parser.add_argument("--background", default="#404040", help=OPTION_HELP["background"])
    parser.add_argument("--transparent", action="store_true", help=OPTION_HELP["transparent"])
    parser.add_argument("--image-only", action="store_true", help=OPTION_HELP["image_only"])
    parser.add_argument("--discard-image", action="store_true", help=OPTION_HELP["discard_image"])


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="audio-swarm",
        description=MAIN_DESCRIPTION,
        epilog=MAIN_EPILOG,
        formatter_class=HelpFormatter,
    )
    parser.add_argument("--lang", default="en", help=GLOBAL_HELP["lang"])
    parser.add_argument("--quiet", action="store_true", help=GLOBAL_HELP["quiet"])
    sub = parser.add_subparsers(dest="command", required=True, metavar="COMMAND")

    waveform = sub.add_parser(
        "waveform", help=COMMAND_HELP["waveform"], description=COMMAND_HELP["waveform"],
        epilog=COMMAND_EPILOG["waveform"], formatter_class=HelpFormatter,
    )
    _add_render_options(waveform)

    circular = sub.add_parser(
        "circular", help=COMMAND_HELP["circular"], description=COMMAND_HELP["circular"],
        epilog=COMMAND_EPILOG["circular"], formatter_class=HelpFormatter,
    )
    _add_render_options(circular)
    circular.add_argument("--mode", choices=CIRCULAR_MODES, default=CircularMode.WAVEFORM, help=OPTION_HELP["mode"])

    sinusoidal = sub.add_parser(
        "sinusoidal", help=COMMAND_HELP["sinusoidal"], description=COMMAND_HELP["sinusoidal"],
        epilog=COMMAND_EPILOG["sinusoidal"], formatter_class=HelpFormatter,
    )
    _add_render_options(sinusoidal)
    sinusoidal.add_argument("--wave-mode", choices=SINUSOIDAL_MODES, default=SinusoidalMode.LINEAR, help=OPTION_HELP["wave_mode"])
    sinusoidal.add_argument("--cycles", type=int, default=24, help=OPTION_HELP["cycles"])
    sinusoidal.add_argument("--amplitude", type=float, default=0.6, help=OPTION_HELP["amplitude"])
    sinusoidal.add_argument("--compression", type=float, default=0.0, help=OPTION_HELP["compression"])
    sinusoidal.add_argument("--wave-shape", choices=SINUSOIDAL_SHAPES, default=SinusoidalShape.SINE, help=OPTION_HELP["wave_shape"])
    sinusoidal.add_argument("--roundness", type=float, default=0.5, help=OPTION_HELP["roundness"])
    sinusoidal.add_argument("--envelope", choices=SINUSOIDAL_ENVELOPES, default=SinusoidalEnvelope.AUDIO, help=OPTION_HELP["envelope"])
    sinusoidal.add_argument("--line-width", type=float, default=2.0, help=OPTION_HELP["line_width"])
    sinusoidal.add_argument("--inner-radius", type=float, default=0.35, help=OPTION_HELP["inner_radius"])
    sinusoidal.add_argument("--outer-radius", type=float, default=0.85, help=OPTION_HELP["outer_radius"])
    sinusoidal.add_argument("--size", type=int, default=2000, help=OPTION_HELP["size"])
    sinusoidal.add_argument("--rotation", type=int, default=0, help=OPTION_HELP["rotation"])

    artwork = sub.add_parser(
        "artwork", help=COMMAND_HELP["artwork"], description=COMMAND_HELP["artwork"],
        epilog=COMMAND_EPILOG["artwork"], formatter_class=HelpFormatter,
    )
    artwork.add_argument("source", help=OPTION_HELP["source_artwork"])

    languages = sub.add_parser(
        "languages", help=COMMAND_HELP["languages"], description=COMMAND_HELP["languages"],
        epilog=COMMAND_EPILOG["languages"], formatter_class=HelpFormatter,
    )
    return parser


def _waveform_settings(args: argparse.Namespace) -> WaveformSettings:
    return WaveformSettings(
        width=args.width, height=args.height, dpi=args.dpi, bars=args.bars, slices=args.slices,
        output_format=args.format, transparent=args.transparent and args.format != "JPG",
        background_color=args.background, solid_color_mode=args.solid, solid_color=args.colors[0],
        gradient_stops=args.colors, reverse_gradient=args.reverse, geometry=args.geometry,
        gradient_direction=args.direction, keep_standalone_image=not args.discard_image,
        generate_image_only=args.image_only, background_image=args.background_image,
        background_fit=args.background_fit, tile_columns=args.tile_columns, tile_spacing=args.tile_spacing,
        tile_opacity=args.tile_opacity, tile_exact=not args.tile_keep_proportions,
    )


def _sinusoidal_settings(args: argparse.Namespace) -> WaveformSettings:
    """Waveform settings carrying the sinusoidal parameters for the chosen wave mode."""
    params = SinusoidalParams(
        cycles=args.cycles, amplitude=args.amplitude, compression=args.compression,
        shape=args.wave_shape, roundness=args.roundness, envelope=args.envelope,
        line_width=args.line_width, inner_radius=args.inner_radius, outer_radius=args.outer_radius,
    )
    settings = _waveform_settings(args)
    if args.wave_mode == SinusoidalMode.CIRCULAR:
        extra = {"sinusoidal_circular": params, "circular_size": args.size, "circular_rotation": args.rotation}
        # Circular images are square: the size replaces width and height.
        return replace(settings, width=args.size, height=args.size, extra=extra)
    return replace(settings, extra={"sinusoidal_linear": params})


def _summary(batch: BatchResult) -> int:
    print(f"Done: {batch.succeeded} succeeded, {batch.failed} failed.")
    for result in batch.results:
        if not result.success:
            print(f"  ✗ {result.source.name}: {result.message}", file=sys.stderr)
    return 0 if batch.results and not batch.failed and not batch.cancelled else 1


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    paths = AppPaths.from_app_dir()
    translator = Translator(paths.language_dir)
    available = translator.discover_languages()

    if args.command == "languages":
        for code, name in available.items():
            print(f"{code}\t{name}")
        return 0
    if args.lang not in available:
        print(f"Unknown language '{args.lang}'. Available: {', '.join(available) or 'none'}", file=sys.stderr)
        return 2
    translator.load(args.lang)

    log = (lambda _message: None) if args.quiet else print
    engine = ProcessingEngine(
        logger=log,
        popup=lambda title, message, kind="info": print(f"{title}: {message}"),
        translator=translator.translate,
    )
    try:
        if args.command == "waveform":
            batch = engine.render_batch(args.source, _waveform_settings(args))
        elif args.command == "circular":
            batch = engine.render_circular_batch(args.source, _waveform_settings(args), mode=args.mode)
        elif args.command == "sinusoidal":
            settings = _sinusoidal_settings(args)
            if args.wave_mode == SinusoidalMode.CIRCULAR:
                batch = engine.render_circular_batch(args.source, settings, mode=CircularMode.SINUSOIDAL)
            else:
                batch = engine.render_batch(args.source, settings)
        else:
            batch = engine.merge_artwork_batch(args.source, args.source, ArtworkSettings())
    except (OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    return _summary(batch)


if __name__ == "__main__":
    sys.exit(main())
