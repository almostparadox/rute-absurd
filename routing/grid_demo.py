#!/usr/bin/env python3
"""Toy grid demo of turn-restricted routing.

Uses a small grid and an edge-state graph: state = (x, y, heading_index).
Dijkstra only allows turns permitted by the chosen mode.

Example: start (1, 4) facing east, goal (1, 3) (south -> a right turn).

- no_left:  right turn straight away (1 right turn, 1 step)
- only_left: cannot turn right, so it loops around a block with 4 left turns
             (the classic "3 lefts = 1 right" trick, plus one extra left to
             line up with the goal)
"""

from __future__ import annotations

import argparse
import heapq
import json
from pathlib import Path

from turn_rules import DIRS, classify_turn, heading_deg, is_allowed


def shortest_route(
    mode: str,
    start: tuple[int, int],
    start_dir: int,
    goal: tuple[int, int],
    size: int = 6,
):
    """Dijkstra over (x, y, direction) states. Returns list of states or None."""
    start_state = (start[0], start[1], start_dir)
    dist = {start_state: 0}
    prev: dict[tuple[int, int, int], tuple[int, int, int]] = {}
    pq: list[tuple[int, tuple[int, int, int]]] = [(0, start_state)]

    while pq:
        cost, state = heapq.heappop(pq)
        if cost != dist.get(state):
            continue
        x, y, d = state
        if (x, y) == goal:
            path = [state]
            while state in prev:
                state = prev[state]
                path.append(state)
            path.reverse()
            return path

        for nd in range(4):
            turn = classify_turn(DIRS[d][2], DIRS[nd][2])
            if not is_allowed(turn, mode):
                continue
            dx, dy, _ = DIRS[nd]
            nx, ny = x + dx, y + dy
            if not (0 <= nx < size and 0 <= ny < size):
                continue
            nxt = (nx, ny, nd)
            new_cost = cost + 1
            if new_cost < dist.get(nxt, float("inf")):
                dist[nxt] = new_cost
                prev[nxt] = state
                heapq.heappush(pq, (new_cost, nxt))
    return None


def route_stats(points: list[tuple[int, int]], start_heading: float) -> dict[str, int]:
    """Count every transition turn, including the departure from start_heading."""
    counts = {"left": 0, "right": 0, "straight": 0, "uturn": 0}
    first = heading_deg(points[1][0] - points[0][0], points[1][1] - points[0][1])
    counts[classify_turn(start_heading, first)] += 1
    for i in range(1, len(points) - 1):
        h1 = heading_deg(points[i][0] - points[i - 1][0], points[i][1] - points[i - 1][1])
        h2 = heading_deg(points[i + 1][0] - points[i][0], points[i + 1][1] - points[i][1])
        counts[classify_turn(h1, h2)] += 1
    return counts


def to_geojson(points: list[tuple[int, int]], props: dict) -> dict:
    return {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "properties": props,
                "geometry": {
                    "type": "LineString",
                    "coordinates": [[x, y] for x, y in points],
                },
            }
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Turn-restricted routing on a toy grid")
    parser.add_argument("--mode", default="only_left", choices=["only_left", "no_left", "only_right", "no_right", "any"])
    parser.add_argument("--size", type=int, default=6, help="grid is size x size, coordinates 0..size-1")
    parser.add_argument("--start", type=int, nargs=2, default=[1, 4], metavar=("X", "Y"))
    parser.add_argument("--goal", type=int, nargs=2, default=[1, 3], metavar=("X", "Y"))
    parser.add_argument("--out", type=Path, default=None, help="optional GeoJSON output path")
    args = parser.parse_args()

    start = (args.start[0], args.start[1])
    goal = (args.goal[0], args.goal[1])
    path = shortest_route(args.mode, start, start_dir=1, goal=goal, size=args.size)  # start facing east
    if path is None:
        raise SystemExit(f"no route found for mode={args.mode}")

    points = [(x, y) for x, y, _ in path]
    stats = route_stats(points, DIRS[1][2])  # start facing east

    print(f"mode:        {args.mode}")
    print(f"start->goal: {start} -> {goal}")
    print(f"steps:       {len(points) - 1}")
    print(f"route:       {' -> '.join(str(p) for p in points)}")
    print("turns:       " + ", ".join(f"{k}={v}" for k, v in stats.items()))

    if args.out:
        props = {"mode": args.mode, "steps": len(points) - 1, "start_heading": DIRS[1][2], **stats}
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(to_geojson(points, props), indent=2) + "\n")
        print(f"wrote:       {args.out}")


if __name__ == "__main__":
    main()
