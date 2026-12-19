"""Turn classification helpers.

Compass headings: 0 = north, 90 = east, 180 = south, 270 = west.
Positive turn delta = clockwise = right turn.
Negative turn delta = counter-clockwise = left turn.

Indonesia drives on the LEFT, so a left turn is the natural/easy turn and
"no left turn" is the awkward constraint.
"""

from __future__ import annotations

import math
from typing import Literal

Turn = Literal["straight", "left", "right", "uturn"]

# Grid directions: (dx east, dy north, heading_deg)
DIRS = [
    (0, 1, 0.0),    # north
    (1, 0, 90.0),   # east
    (0, -1, 180.0), # south
    (-1, 0, 270.0), # west
]

ALLOWED: dict[str, set[str]] = {
    "any": {"straight", "left", "right", "uturn"},
    "only_left": {"straight", "left"},
    "no_left": {"straight", "right"},
    "only_right": {"straight", "right"},
    "no_right": {"straight", "left"},
}

STRAIGHT_TOLERANCE = 30.0
UTURN_TOLERANCE = 150.0


def heading_deg(dx: float, dy: float, *, y_is_up: bool = True) -> float:
    """Return compass heading in degrees for a vector.

    dx points east. For geographic coordinates pass dy = north (latitude) with
    y_is_up=True; for screen/grid coordinates where y grows south, pass
    y_is_up=False or negate dy yourself.
    """
    if y_is_up:
        return math.degrees(math.atan2(dx, dy)) % 360.0
    return math.degrees(math.atan2(dx, -dy)) % 360.0


def turn_delta(prev_heading: float, next_heading: float) -> float:
    """Signed turn angle in (-180, 180]. Positive = right, negative = left."""
    return (next_heading - prev_heading + 180.0) % 360.0 - 180.0


def classify_turn(
    prev_heading: float,
    next_heading: float,
    *,
    straight_tolerance: float = STRAIGHT_TOLERANCE,
    uturn_tolerance: float = UTURN_TOLERANCE,
) -> Turn:
    """Classify the turn between two compass headings."""
    delta = turn_delta(prev_heading, next_heading)
    if abs(delta) <= straight_tolerance:
        return "straight"
    if abs(delta) >= uturn_tolerance:
        return "uturn"
    return "right" if delta > 0 else "left"


def is_allowed(turn: Turn, mode: str) -> bool:
    """Check whether a turn is allowed in the given routing mode.

    U-turns are excluded from every mode by default; add "uturn" to ALLOWED
    for modes where U-turns should be permitted.
    """
    if mode not in ALLOWED:
        raise ValueError(f"unknown mode {mode!r}; choose from {sorted(ALLOWED)}")
    return turn in ALLOWED[mode]
