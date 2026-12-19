# routing

Turn classification + toy demo. See [`../docs/routing.md`](../docs/routing.md) for the real-data plan.

## Files

- `turn_rules.py` — heading math, turn classification, allowed-turn modes
- `grid_demo.py` — Dijkstra over `(x, y, heading)` states on a small grid (stdlib only)
- `count_turns.py` — count turns in any GeoJSON `LineString`

## Run

```bash
python grid_demo.py --mode only_left
python grid_demo.py --mode no_left
python grid_demo.py --mode only_left --out out/demo.geojson
python count_turns.py out/demo.geojson
```

Next step: replace the synthetic grid with an edge-based graph over OSM Java data.
