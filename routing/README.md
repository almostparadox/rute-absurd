# routing

Experiments for Rute Absurd. All current scripts use only the Python standard library.

## Files

- `tsp_demo.py` — synthetic Jakarta warteg points → nearest-neighbor TSP → 2-opt, optional GeoJSON export
- `turn_rules.py` — heading math, turn classification, allowed-turn modes
- `grid_demo.py` — Dijkstra over `(x, y, heading)` states on a small grid
- `count_turns.py` — count turns in any GeoJSON `LineString`

## Run

```bash
# TSP demo
python tsp_demo.py --n 40 --seed 42
python tsp_demo.py --n 80 --seed 7 --out out/tour.geojson

# Turn-constrained routing demo
python grid_demo.py --mode only_left
python grid_demo.py --mode no_left
python grid_demo.py --mode only_left --out out/demo.geojson
python count_turns.py out/demo.geojson
```

## Next steps

- Replace synthetic warteg points with real POIs + OSRM road-distance matrix
- Replace the synthetic grid with an edge-based graph over OSM Java data
- See [`../docs/tsp.md`](../docs/tsp.md) and [`../docs/routing.md`](../docs/routing.md)
