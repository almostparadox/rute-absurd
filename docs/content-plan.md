# Content Plan

Short-form, vertical (1080 × 1920, 30 fps), 30–60 seconds. Hook in the first 2 seconds. Text overlays carry the story; music + SFX, no voice-over required.

## Series: Rute Absurd Indonesia

### Episode 1 — Jakarta → Banyuwangi, tanpa belok kiri

**Hook options**

- "Aku coba ke Banyuwangi tanpa belok kiri sekali pun."
- "Dari Jakarta ke Banyuwangi, tapi belok kiri dilarang."
- "Kenapa rute ini muter-muter? Karena 3 kali belok kiri = belok kanan."

**Beats**

1. Map of Java, start pin Jakarta, end pin Banyuwangi.
2. Car starts moving; on-screen counter: `BELOK KIRI: 0`.
3. Route does something silly: loops around blocks, overshoots, U-turns.
4. Zoom on the worst detour; show distance/time comparison vs normal route.
5. End card: `Belok kiri: 0` + total distance + total turns.

**Stats to compute**

- total distance vs normal route distance
- estimated drive time
- left turns (must be 0), right turns, U-turns, loops

**Important note:** Indonesia drives on the **left**, so a left turn is the natural/easy turn. "Tanpa belok kiri" is the awkward constraint; "hanya belok kiri" is the UPS-style one. Define which one the episode uses and keep the title honest.

### Episode 2 — Jalur terpendek ke setiap warteg di Jakarta

Two possible formats:

- **Fan-out:** from one starting point, show the shortest path to every warteg as a branching route tree. Computationally easy (single-source shortest path tree); looks like roots spreading over the city.
- **Visit-all:** a route that visits N wartegs. TSP is NP-hard; use nearest-neighbor + 2-opt heuristic on 100–1,000 POIs. Pick a manageable subset/cluster for the video.

**Hook options**

- "Dari satu titik, aku buka jalan ke semua warteg di Jakarta."
- "Peta Jakarta kalau semua jalan berujung ke warteg."

**Data note:** OSM has sparse `warteg` tagging. Compare OSM Overpass, Foursquare OS Places, and a hand-curated list before committing. Avoid scraping GoFood/Grab/Google Maps against their ToS.

### Episode 3 — Only-left vs no-left side-by-side

Split screen: same start/end, two turn rules. Show how "3 lefts = 1 right" changes the route length.

### Episode 4 — Kenapa UPS jarang belok kiri?

Explainer on right-turn-only routing: fuel savings, time, safety; tie back to Indonesia's left-hand traffic (there, "left-turn-only" would be the UPS trick).

## Caption / title keywords

`belok kiri`, `rute absurd`, `Jakarta Banyuwangi`, `warteg`, `OpenStreetMap`, `routing`, `peta`, `shortest path`, `UPS no left turn`.

## Publishing checklist

- [ ] Vertical 1080 × 1920 export, under 60s
- [ ] Hook visible in first frame
- [ ] Counters readable on a phone screen
- [ ] OSM / tile attribution in caption or end card
- [ ] Cover image (route thumbnail)
- [ ] Cross-post to TikTok, Reels, Shorts
