# Content Plan

Short-form, vertical (1080 × 1920, 30 fps), 30–60 seconds. Hook in the first 2 seconds. Text overlays carry the story; music + SFX, no voice-over required.

**Series:** Rute Absurd — turning routing and optimization problems into satisfying maps.

## Problem types we can milk

| Problem | Example | Visual hook |
| --- | --- | --- |
| TSP (visit all) | Visit every warteg in Jakarta | Route untangling: nearest neighbor → 2-opt → optimal |
| Shortest path tree | From one point to every warteg | Root-like branches spreading across the map |
| Turn-constrained routing | Jakarta → Banyuwangi tanpa belok kiri | Loops, detours, turn counter stuck at 0 |
| VRP | Multiple couriers for all wartegs | Colored routes, balancing load |
| Chinese postman | Cover every street in a district | Absurd repeating loops |
| Isochrones | Where can you reach in 15 minutes? | Blob growth over the map |

## Episode 1 — Jalur terpendek ke setiap warteg di Jakarta

Could be the flagship: TSP is a named, recognizable math problem and warteg is culturally iconic.

**Formats**

- **Visit-all TSP:** pick 20–100 wartegs, show nearest-neighbor tour then 2-opt/optimal. Distance counter drops. See [`tsp.md`](tsp.md).
- **Fan-out SSSP:** from one start point, show shortest path to every warteg as a route tree (likes roots). Easy to compute, visually stunning.
- **Nearest-warteg map:** color every point in Jakarta by its nearest warteg (Voronoi-ish).

**Hook options**

- "Aku coba datangi semua warteg di Jakarta dengan rute terpendek."
- "Kenapa rute ini lebih pendek 15% dari rute awal?"
- "Dari satu titik, aku buka jalan ke semua warteg di Jakarta."

**Data note:** OSM has sparse `warteg` tagging. Compare OSM Overpass, Foursquare OS Places, and a hand-curated list before committing. Avoid scraping GoFood/Grab/Google Maps against their ToS. Say "100 warteg" rather than "semua warteg" if it's a subset.

## Episode 2 — Jakarta → Banyuwangi, tanpa belok kiri

Turn-constrained routing.

**Hook options**

- "Aku coba ke Banyuwangi tanpa belok kiri sekali pun."
- "Dari Jakarta ke Banyuwangi, tapi belok kiri dilarang."
- "Kenapa rute ini muter-muter? Karena 3 kali belok kiri = belok kanan."

**Beats**

1. Map of Java, start pin Jakarta, end pin Banyuwangi.
2. Car starts moving; on-screen counter: `BELOK KIRI: 0`.
3. Route loops around blocks, overshoots, U-turns.
4. Zoom on the worst detour; compare distance/time vs normal route.
5. End card: `Belok kiri: 0` + total distance + total turns.

**Important:** Indonesia drives on the **left**, so "tanpa belok kiri" is the awkward constraint, while "hanya belok kiri" is the UPS-style trick.

## Episode 3 — Only-left vs no-left side-by-side

Same start/end, two turn rules. Show how "3 lefts = 1 right" changes route length.

## Episode 4 — Kenapa UPS jarang belok kiri?

Explainer on right-turn-only routing: fuel, time, safety; tie back to Indonesia's left-hand traffic.

## Caption / title keywords

`rute absurd`, `TSP`, `traveling salesman`, `warteg`, `Jakarta`, `Banyuwangi`, `belok kiri`, `shortest path`, `OpenStreetMap`, `routing`, `peta`.

## Publishing checklist

- [ ] Vertical 1080 × 1920 export, under 60s
- [ ] Hook visible in first frame
- [ ] Counters/labels readable on a phone screen
- [ ] Problem named honestly (TSP vs shortest path vs VRP)
- [ ] OSM / tile attribution in caption or end card
- [ ] Cover image (route thumbnail)
- [ ] Cross-post to TikTok, Reels, Shorts
