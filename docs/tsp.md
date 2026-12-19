# TSP & Routing Optimization Notes

## Naming: which problem is which?

| Question | Problem | Complexity | Good for video? |
| --- | --- | --- | --- |
| "Shortest path from one point to every warteg" | Single-source shortest path tree (SSSP) | Easy (Dijkstra) | Yes — fan-out route tree |
| "Visit every warteg once and come back" | Traveling Salesman Problem (TSP) | NP-hard | Yes — route drawing + distance counter |
| "Visit every warteg, can end anywhere" | Shortest Hamiltonian path | NP-hard | Yes — same as TSP with dummy depot |
| "Deliver to all wartegs with capacity constraints" | Vehicle Routing Problem (VRP) | NP-hard | Yes — multiple colored routes |
| "Drive every street in Jakarta once" | Chinese Postman Problem | Easy-ish | Yes — absurd road coverage |

Pick the problem name honestly in the title; the visualization is stronger when the framing matches the math.

## TSP algorithms (from quick to strong)

1. **Nearest neighbor** — fast, usually ~20–30% worse than optimal. Great for the "before" shot.
2. **2-opt / Or-opt / 3-opt** — local search; 2-opt usually gets within a few percent. Implemented in `routing/tsp_demo.py`.
3. **OR-Tools Routing** (`ortools.constraint_solver`) — easy API, good for hundreds to thousands of POIs; supports VRP variants.
4. **LKH / Concorde** — near-optimal/exact for medium instances; good for a "the real optimal is X km" comparison.
5. **Held-Karp** — exact for N ≤ ~20, only useful for a small demo/explainer.

For short-form video, the killer beat is usually:

> nearest neighbor = 412 km → 2-opt = 348 km → optimal = 341 km

with the route visibly untangling on screen.

## Real-data pipeline

1. **POIs:** OSM Overpass (`amenity=restaurant`/`fast_food`, name contains "warteg"), Foursquare OS Places, or a hand-curated list. Filter duplicates/closed places; keep a `name` field for overlays.
2. **Distance matrix:** OSRM `/table` or Valhalla matrix on an OSM extract, not straight-line haversine, once roads matter. Cache it (`data/` is gitignored).
3. **Solve:** `routing/tsp_demo.py` for a quick demo, OR-Tools/LKH for real instances.
4. **Export:** GeoJSON tour + stats JSON (n, total km, algorithm, improvement %).
5. **Visualize:** progressive route drawing, numbered stops, distance counter, side-by-side comparison.

## POI data caveats

- OSM warteg coverage in Jakarta is sparse; check actual counts before committing to "every warteg".
- Foursquare OS Places has wider coverage but noise/duplicates.
- Google Places is more complete but paid and has caching/ToS restrictions — avoid depending on it for a public repo.
- A curated list of 20–100 iconic wartegs may make a better story than "all" with bad data. Say "100 warteg" instead of "semua warteg" if that's what you did.

## Video angles

- **"Aku datangi semua warteg di Jakarta"** — build route live: nearest neighbor vs 2-opt vs optimal.
- **"Rute paling boros vs paling efisien"** — worst/random tour vs optimized.
- **"Warteg terdekat dari setiap titik di Jakarta"** — Voronoi / nearest-warteg map.
- **"Satu titik, semua warteg"** — shortest-path tree fan-out.
- **"Keliling Jakarta lewat semua warteg"** — Chinese postman / road coverage variant.
