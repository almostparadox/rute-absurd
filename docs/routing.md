# Routing Notes

Notes for turn-constrained routing experiments (e.g. Jakarta → Banyuwangi tanpa belok kiri). For TSP and other optimization experiments, see [`tsp.md`](tsp.md).

## Turn classification

Work with compass headings: `0° = north`, `90° = east`, `180° = south`, `270° = west`.

For consecutive segments with headings `h1` and `h2`:

```
delta = (h2 - h1 + 180) % 360 - 180
```

- `delta` positive → clockwise = **right**
- `delta` negative → counter-clockwise = **left**
- near `0` → **straight**
- near `±180` → **U-turn**

Defaults in `routing/turn_rules.py`: straight within ±30°, U-turn within 150° of ±180°, otherwise left/right. Tune these for noisy map geometry.

> Remember: Indonesia drives on the **left**. A left turn is the natural turn; a right turn crosses oncoming traffic. So "tanpa belok kiri" is the hard/awkward constraint, while "hanya belok kiri" mirrors the UPS right-turn-only trick.

## Modes

| Mode | Allowed turns (default) |
| --- | --- |
| `only_left` | straight, left |
| `no_left` | straight, right |
| `only_right` | straight, right |
| `no_right` | straight, left |
| `any` | everything |

U-turns are excluded by default. Decide explicitly whether a U-turn is allowed and whether it counts as a left/right turn — this changes routes massively.

## Edge-based graph (real OSM data)

A normal node-based graph loses heading information. Build a state graph where:

- **state** = (incoming directed edge) or `(prev_node, current_node)`
- **transition** to next edge is allowed only if the turn between the two edges satisfies the chosen mode
- **edge weight** = travel time or distance

Then run Dijkstra from all start edges to the target.

Practical options:

1. **Python:** `osmnx` to download/parse OSM → convert to edge list → custom Dijkstra over `(u, v)` states with `networkx`/`heapq`. Fine for Jakarta; Java-wide graph is large.
2. **pgRouting:** edge-based routing with turn costs/restrictions; more setup.
3. **GraphHopper / Valhalla:** fast, but hard turn-direction filters are awkward; custom models don't easily forbid exact turn angles.
4. **Quick-and-dirty:** get a normal route, count violations, reroute around blocks. Good enough for a meme-style short.

## Things to decide per episode

- [ ] U-turn policy (allowed? counted as what?)
- [ ] Road types included: toll roads, ferries, pedestrian ways, private roads
- [ ] Toll exits / ramp merges / forks — angle-based or ignored?
- [ ] Angle thresholds for straight / left / right / U-turn
- [ ] Cost function: shortest distance vs fastest time vs fewest turns
- [ ] Whether the route must stay on Java (no ferries) for Jakarta → Banyuwangi

## Data sources

- OSM extracts: Geofabrik (Indonesia) or BBBike custom extract (Java/Jakarta)
- OSM Overpass API for small queries (e.g. warteg POIs)
- Foursquare OS Places for broader POI coverage
- Curated local list as a fallback for wartegs

## Performance / environment

- Heavy graph builds: laptop, cloud VM, or GitHub Codespaces. Termux on Android is fine for scripts and short renders, painful for Java-wide OSM processing.
- Cache raw OSM extracts outside git (`data/` is gitignored).
- Validate output by re-counting turns on the final GeoJSON with `routing/count_turns.py`.
