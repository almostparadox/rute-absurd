# Visit every warteg in Jakarta with the shortest route

- **id:** 001-warteg-tsp
- **status:** idea
- **problem type:** TSP (visit-all; optionally open tour)
- **region / area:** Jakarta
- **start / end:** one starting warteg (or depot) → return to start or open end
- **constraints / rule:** visit each selected warteg once; road distance matrix

## Why it's interesting

Warteg is culturally iconic and "visit every warteg in Jakarta" is an absurd, instantly understandable goal. The math has a clean story: naive nearest-neighbor route looks chaotic, 2-opt untangles it, distance drops visibly.

## Hook (first 2 seconds)

- Text: "Aku datangi 100 warteg di Jakarta. Rute pertama… ngawur."
- Visual: tangled spaghetti route flash over Jakarta

## Data / tooling needs

- POIs: curated list of 20–100 wartegs (OSM sparse; try Foursquare OS Places or manual list)
- Distance matrix: OSRM `/table` or Valhalla on OSM extract (fallback: haversine for prototype)
- Algorithms: nearest neighbor → 2-opt; compare with OR-Tools/LKH if available
- Current demo: `routing/tsp_demo.py` (synthetic points, haversine)

## Story beats (rough)

1. Show tangled nearest-neighbor route + distance (e.g. 140 km).
2. "Tapi bisa lebih pendek?"
3. 2-opt untangles route, swaps tick, distance drops (e.g. 121 km, 13.9% shorter).
4. Zoom out: clean final route + stats.
5. CTA: "Kota mana selanjutnya?"

## Voice-over outline (Indonesian, AI-narrated)

- Hook: "Aku datangi 100 warteg di Jakarta. Rute pertama… ngawur."
- Setup: "Aku mulai dari satu warteg dan coba mampir ke semuanya."
- Turn: "Rute ini masih bisa dipendekin."
- Payoff: "Dari seratus empat puluh kilometer jadi seratus dua puluh satu kilometer. Lebih pendek empat belas persen."
- CTA: "Mau aku coba kota apa selanjutnya?"

## Notes / risks

- OSM warteg coverage is sparse; clarify "100 warteg" vs "semua warteg".
- Real road distance matrix matters once roads replace straight lines.
- Avoid scraping GoFood/Grab/Google Maps against ToS.
