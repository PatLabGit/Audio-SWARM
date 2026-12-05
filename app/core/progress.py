"""Progress messages exchanged between the engine and any front end.

The engine reports progress as ``(message, current, total)``. The message text is
produced by ``format_progress`` and decoded by ``parse_progress`` so front ends never
need to know the wording. The text is unchanged from earlier versions.
"""
from __future__ import annotations

import re
from dataclasses import dataclass


class ProgressKind:
    RENDER = "render"
    CIRCULAR = "circular"
    MERGE = "merge"


_PREFIXES = (
    (ProgressKind.MERGE, "Merging Pair "),
    (ProgressKind.CIRCULAR, "Circular: Rendering "),
    (ProgressKind.RENDER, "Rendering "),
)
_PAIR_SEPARATOR = " 🔗 "
_PATTERN = re.compile(r"(\d+)/(\d+):\s*(.*)")


@dataclass(frozen=True)
class ProgressInfo:
    """Decoded progress message. ``kind`` is None when the detail is not recognised."""
    index: int
    total: int
    kind: str | None
    name: str = ""
    partner: str = ""


def format_progress(kind: str, index: int, total: int, name: str, partner: str | None = None) -> str:
    """Build the message for item ``index`` of ``total`` (``partner`` is the artwork for MERGE)."""
    prefix = dict((k, p) for k, p in _PREFIXES)[kind]
    detail = f"{prefix}{name}" + (f"{_PAIR_SEPARATOR}{partner}" if kind == ProgressKind.MERGE else "")
    return f"{index}/{total}: {detail}"


def parse_progress(message: str) -> ProgressInfo | None:
    """Decode a message from ``format_progress``; None when it has no ``N/M:`` prefix."""
    match = _PATTERN.match(message)
    if not match:
        return None
    index, total, detail = int(match.group(1)), int(match.group(2)), match.group(3)
    for kind, prefix in _PREFIXES:
        if detail.startswith(prefix):
            rest = detail[len(prefix):]
            if kind == ProgressKind.MERGE and _PAIR_SEPARATOR in rest:
                name, partner = rest.split(_PAIR_SEPARATOR, 1)
                return ProgressInfo(index, total, kind, name, partner)
            if kind == ProgressKind.MERGE:
                break  # "Merging Pair" without a pair is not a valid merge message
            return ProgressInfo(index, total, kind, rest)
    return ProgressInfo(index, total, None)
