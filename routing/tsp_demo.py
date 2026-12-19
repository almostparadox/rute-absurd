#!/usr/bin/env python3
"""Toy TSP demo on synthetic "warteg" points around Jakarta.

Pipeline: generate points -> nearest-neighbor tour -> 2-opt improvement.
Uses haversine distance and stdlib only.

Example:
    python tsp_demo.py --n 40 --seed 42
    python tsp_demo.py --n 80 --seed 7 --out out/tour.geojson
"""

from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path

EARTH_RADIUS_KM = 6371.0088


def haversine_km(a: tuple[float, float], b: tuple[float, float]) -> float:
    lon1, lat1 = a
    lon2, lat2 = b
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = phi2 - phi1
    dl = math.radians(lon2 - lon1)
    h = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dl / 2) ** 2
    return 2 * EARTH_RADIUS_KM * math.asin(min(1.0, math.sqrt(h)))


def synthetic_wartegs(n: int, seed: int = 42) -> list[tuple[float, float]]:
    """Deterministic synthetic points scattered around Jakarta."""
    rng = random.Random(seed)
    return [
        (106.75 + rng.random() * 0.18, -6.32 + rng.random() * 0.22)
        for _ in range(n)
    ]


def tour_length(points: list[tuple[float, float]], tour: list[int]) -> float:
    return sum(
        haversine_km(points[tour[i]], points[tour[(i + 1) % len(tour)]])
        for i in range(len(tour))
    )


def nearest_neighbor(points: list[tuple[float, float]], start: int = 0) -> list[int]:
    unvisited = set(range(len(points)))
    tour = [start]
    unvisited.remove(start)
    current = start
    while unvisited:
        nxt = min(unvisited, key=lambda j: haversine_km(points[current], points[j]))
        tour.append(nxt)
        unvisited.remove(nxt)
        current = nxt
    return tour


def two_opt(points: list[tuple[float, float]], tour: list[int], max_passes: int = 200) -> list[int]:
    """Closed-tour 2-opt local search."""
    tour = list(tour)
    n = len(tour)
    if n < 4:
        return tour

    for _ in range(max_passes):
        improved = False
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                a, b = tour[i - 1], tour[i]
                c, d = tour[j], tour[(j + 1) % n]
                if a == d:
                    continue
                delta = (
                    haversine_km(points[a], points[c])
                    + haversine_km(points[b], points[d])
                    - haversine_km(points[a], points[b])
                    - haversine_km(points[c], points[d])
                )
                if delta < -1e-9:
                    tour[i : j + 1] = reversed(tour[i : j + 1])
                    improved = True
        if not improved:
            break
    return tour


def to_geojson(
    points: list[tuple[float, float]],
    tour: list[int],
    props: dict,
) -> dict:
    features = []
    for i, (lon, lat) in enumerate(points):
        features.append(
            {
                "type": "Feature",
                "properties": {"id": i, "kind": "warteg"},
                "geometry": {"type": "Point", "coordinates": [lon, lat]},
            }
        )
    ring = [[points[i][0], points[i][1]] for i in tour]
    ring.append(ring[0])
    features.append(
        {
            "type": "Feature",
            "properties": {"kind": "tour", **props},
            "geometry": {"type": "LineString", "coordinates": ring},
        }
    )
    return {"type": "FeatureCollection", "features": features}


def main() -> None:
    parser = argparse.ArgumentParser(description="TSP demo on synthetic warteg points")
    parser.add_argument("--n", type=int, default=40, help="number of points")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--no-2opt", action="store_true", help="skip 2-opt improvement")
    parser.add_argument("--out", type=Path, default=None, help="optional GeoJSON output path")
    args = parser.parse_args()

    if args.n < 3:
        raise SystemExit("--n must be at least 3")

    points = synthetic_wartegs(args.n, args.seed)
    nn_tour = nearest_neighbor(points, start=0)
    final_tour = nn_tour if args.no_2opt else two_opt(points, nn_tour)

    nn_km = tour_length(points, nn_tour)
    final_km = tour_length(points, final_tour)
    improvement = 0.0 if nn_km == 0 else (nn_km - final_km) / nn_km * 100.0

    print(f"points:            {args.n} (seed={args.seed})")
    print(f"nearest neighbor:  {nn_km:.1f} km")
    print(f"2-opt:             {final_km:.1f} km")
    print(f"improvement:       {improvement:.1f}%")

    if args.out:
        props = {
            "n": args.n,
            "seed": args.seed,
            "algorithm": "nearest_neighbor" if args.no_2opt else "nearest_neighbor+2opt",
            "nearest_neighbor_km": round(nn_km, 2),
            "final_km": round(final_km, 2),
            "improvement_pct": round(improvement, 2),
        }
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(to_geojson(points, final_tour, props), indent=2) + "\n")
        print(f"wrote:             {args.out}")


if __name__ == "__main__":
    main()
