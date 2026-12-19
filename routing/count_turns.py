#!/usr/bin/env python3
"""Count turn types along a GeoJSON LineString route."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from turn_rules import classify_turn, heading_deg


def heading_between(p1: list[float], p2: list[float]) -> float:
    """Compass heading between [lon, lat] points (equirectangular approx)."""
    lat_mid = math.radians((p1[1] + p2[1]) / 2.0)
    dx = (p2[0] - p1[0]) * math.cos(lat_mid)
    dy = p2[1] - p1[1]
    return heading_deg(dx, dy)


def load_line(path: Path) -> tuple[list[list[float]], dict]:
    data = json.loads(path.read_text())
    if data.get("type") == "FeatureCollection":
        feature = data["features"][0]
    elif data.get("type") == "Feature":
        feature = data
    else:
        feature = {"geometry": data, "properties": {}}
    geom = feature["geometry"]
    if geom["type"] != "LineString":
        raise SystemExit(f"expected LineString, got {geom['type']}")
    return geom["coordinates"], feature.get("properties", {})


def main() -> None:
    parser = argparse.ArgumentParser(description="Count left/right/straight/U-turns in a GeoJSON route")
    parser.add_argument("path", type=Path)
    parser.add_argument("--start-heading", type=float, default=None, help="initial compass heading; also read from GeoJSON properties if present")
    args = parser.parse_args()

    coords, props = load_line(args.path)
    start_heading = args.start_heading if args.start_heading is not None else props.get("start_heading")
    counts = {"left": 0, "right": 0, "straight": 0, "uturn": 0}
    turns: list[tuple[int, str, list[float]]] = []

    first_heading = heading_between(coords[0], coords[1])
    if start_heading is not None:
        turn = classify_turn(float(start_heading), first_heading)
        counts[turn] += 1
        if turn in ("left", "right", "uturn"):
            turns.append((0, turn, coords[0]))

    for i in range(1, len(coords) - 1):
        h1 = heading_between(coords[i - 1], coords[i])
        h2 = heading_between(coords[i], coords[i + 1])
        turn = classify_turn(h1, h2)
        counts[turn] += 1
        if turn in ("left", "right", "uturn"):
            turns.append((i, turn, coords[i]))

    print(f"points: {len(coords)}")
    print("turns:  " + ", ".join(f"{k}={v}" for k, v in counts.items()))
    for i, turn, coord in turns:
        print(f"  #{i}: {turn} at {coord}")


if __name__ == "__main__":
    main()
