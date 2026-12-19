# Visual Design Guideline (evidence-based)

Research snapshot: **19 Dec 2026**, YouTube Shorts search results sorted by view count, plus first-frame/thumbnail review. Method: queried top-performing formats for `map animation`, `algorithm visualization`, `dijkstra`, `a star`, `traveling salesman`, `route optimization`, `shortest path`, `peta indonesia`, `peta jakarta`, `rute`, `google maps algorithm`, and related terms. View counts are rounded snapshots and change over time. TikTok not directly sampled; Indonesian "peta berjalan / timeline maps" tutorial demand is used as a proxy for local format interest.

This document is the canonical visual spec. [`visual-hooks.md`](visual-hooks.md) covers storytelling; this file covers look, layout, color, type, and motion.

---

## 1. What the most-viewed videos actually look like

| Views | Video | What we can learn |
| ---: | --- | --- |
| 53M | [The algorithm Behind Google Maps: Dijkstra And A-star](https://www.youtube.com/shorts/bYjpj5pAbRY) | Dark navy street map; electric-blue explored cells bloom outward; red home pin + green destination; tiny white label above map; no face, no intro. |
| 25M | [evolusi negara Indonesia](https://www.youtube.com/shorts/2jkq8Xltqns) | Satellite map, giant white + red uppercase Indonesian text, flag/country imagery, national-pride hook. |
| 11M | [BFS vs DFS in Maze](https://www.youtube.com/shorts/0tbhUumLwLQ) | Stacked side-by-side comparison; black background; blue maze + gold visited/path; labels only `DFS` / `BFS`; pure algorithm motion. |
| 9.9M | [4 Algorithms Battle for Total Territory control](https://www.youtube.com/shorts/RvSTM7ls5o4) | Competition framing: algorithms as contestants; territory/coverage race. |
| 6.9M | [These are 5 Billion dollar Map Algorithms](https://www.youtube.com/shorts/kHhuBnlM50U) | Dark map + blue explored mesh + stat card; "algorithm behind maps" framing. |
| 4.7M | [Seberapa jauh INDONESIA membentang...](https://www.youtube.com/shorts/yauLYtJcauU) | Bright blue background, ranking bars/rows, flags, yellow header, big title `SIAPA PALING PANJANG?`; comparison + national scale. |
| 4.1M | [Jakarta Has 6 Dimensions!](https://www.youtube.com/shorts/qTdbUPfUt54) | Satellite map + flat colored region overlays + cheeky labels; local knowledge as meme. |
| 2.3M | [Dijkstra's Algorithm vs A* Search](https://www.youtube.com/shorts/aXdS8QC2f1M) | Two panels on black; blue visited area vs yellow A* path; white metric lines (`cells visited`). |
| 1.8M | [Dijkstra's Algorithm vs A* Search](https://www.youtube.com/shorts/bTEzBlmM0xk) | Two panels on black; rainbow path + blue/green visited cells; minimal labels; performance counters. |
| 1.5M | [Kabupaten dan kota di Provinsi DKI Jakarta](https://www.youtube.com/shorts/Ywgsh0bqUlQ) | Satellite relief, white cutout map, official emblem, two-line giant title `DKI JAKARTA`; one-map focus. |
| 1.4M | [Kalau Jakarta Jadi Negara, Setara Negara Apa?](https://www.youtube.com/shorts/k9tIDfs41dY) | Satellite map + red arrow annotation + white/red boxed question text. |
| 1M | [Peta GTA 6 Ditaruh di Jakarta](https://www.youtube.com/shorts/mly9BI3giyI) | Dark street grid + yellow highlighted zone + purple pill label; familiar thing × local place. |
| 573K | [33 years to visit every pub on Earth](https://www.youtube.com/shorts/enVKk6ixO1I) | Dark map, glowing gold route/density, compact stats card top, bold white caption bottom. Closest analog to "route to every X". |
| 36K | [Fastest route to every McDonald's in Australia](https://www.youtube.com/shorts/Q6nyTLiUjmI) | Same route-to-every template; shows the format is repeatable. |
| 12K | [Travelling salesman problem, 100 cities, animation](https://www.youtube.com/shorts/jaEUaCHHdFA) | Clean white background, black dots, dark-blue path, red start pin. Good visual, but the math acronym in the title does not hook mass viewers. |
| 2.4M | [Why UPS Trucks Almost Never Turn Left](https://www.youtube.com/watch?v=zid3RxWQbVg) | Isometric 3D explainer, big warm-toned title, green check / red cross visual grammar. |
| 1.7M | [Clean 3D Animated Travel Map Tutorial](https://www.youtube.com/watch?v=p2O2VYm0uvo) | Demand for "glowing route on map" travel visuals. |
| 249K | [cara membuat peta berjalan maps animasi traveling viral tiktok](https://www.youtube.com/watch?v=bxkuw8mvGeE) | Indonesian creators are actively searching for this exact map-animation style. |

### Key findings

1. **Dark map + one neon state is the dominant high-performing look** for algorithm/routing visuals. Black/charcoal background makes the route/explored area pop.
2. **Comparison beats explanation.** "Dijkstra vs A*", "BFS vs DFS", "Nearest Neighbor vs 2-opt" outperform single-route explainers in the same niche.
3. **"Google Maps" is a stronger hook than "TSP".** Shorts titled with the problem acronym sit in the 1K–87K range; the "algorithm behind Google Maps" Short reached 53M. Name the familiar thing first, math second.
4. **Indonesian map Shorts win with scale, comparison, national identity, and local familiarity** — "seberapa besar/panjang", "kalau Jakarta jadi negara", administrative regions, GTA 6 dropped into Jakarta.
5. **Route-to-every-X is a validated repeatable template**: dark map, glowing route/heat layer, compact stat card, huge caption. ("Visit every pub on Earth" 573K; McDonald's Australia 36K.)
6. **Everything is readable at a glance**: one hero map, 1–3 short text lines, 2–4 colors, big bold type. No small paragraphs on the map.
7. **Continuous algorithm motion is the entertainment**: blue exploration filling, path drawing, counters ticking, side-by-side panels evolving in sync.

---

## 2. Three approved visual styles

Use one style per episode. Don't mix all three in one video.

### Style A — "Algorithm Dark" (default for routing / TSP)

- Full-bleed dark street map or graph on near-black background.
- Route/visited state in **electric blue**; best path in **gold/yellow**; start pin **green**, end pin **red**.
- Optional split-screen/stacked "before vs after" or "algorithm A vs B".
- Top: small white label + metric line. Bottom: big white caption or stat card.
- Reference: 53M Dijkstra, 11M BFS vs DFS, 2.3M Dijkstra vs A*.

### Style B — "Satellite Local" (default for Jakarta / Indonesia geography hooks)

- Full-bleed satellite or shaded-relief map, slightly darkened.
- Flat color overlays (red/orange/yellow/purple) on regions, white cutout for focus area, colored pill labels.
- Big uppercase Indonesian title, white with dark stroke; optional red box for the question; curved arrow annotation.
- Reference: 25M evolusi Indonesia, 4.1M Jakarta 6 Dimensions, 1.5M DKI Jakarta, 1.4M Jakarta = Negara Apa, 1M GTA 6 Jakarta.

### Style C — "Bright Infographic" (for rankings / scale comparisons)

- Solid deep-blue or cream background, rows/bars with flags or icons, yellow header strip, rounded white cards.
- Big title as a question: `SIAPA PALING PANJANG?`, `SEBESAR APA?`
- Reference: 4.7M Seberapa jauh Indonesia.

---

## 3. Design tokens

Machine-readable tokens live in [`video/design-tokens.json`](../video/design-tokens.json).

### Color

| Role | Hex | Usage |
| --- | --- | --- |
| Background / map base | `#0A0E18` | near-black navy canvas |
| Map roads | `#2A3345` | low-contrast street lines |
| Map water | `#0D1B2A` | dark blue-black |
| Explored / visited | `#2F7DFF` | Dijkstra/BFS visited cells, area fill |
| Route / highlight | `#FFD400` | final path, optimized route, key number |
| Route core | `#FFFFFF` | white core stroke on top of accent |
| Start pin | `#2BE36B` | green |
| End pin | `#FF3B30` | red |
| Alert / question box | `#E53935` | red boxes, warning icons |
| Accent purple | `#A45CFF` | region labels/pills (sparingly) |
| Primary text | `#FFFFFF` | captions, titles |
| Secondary text | `#9AA7BD` | metrics, attribution |
| Satellite overlay orange | `#FF7A1A` | region highlight on satellite |
| Bright-style blue | `#1E4FA8` | Style C background |
| Cream card | `#FFF4D6` | Style C cards |
| Positive green | `#2BE36B` | check marks, improvement % |

Rules:

- Maximum **3 accent colors** on screen at once: explored blue, route gold, pin red/green. Everything else neutral.
- Always pair accent with white core/outline for readability on any map.
- Keep region fills at 55–80% opacity so roads remain visible underneath.
- Never use pastel/muted route colors on a dark map.

### Typography

| Role | Font | Size (1080×1920) | Style |
| --- | --- | --- | --- |
| Hook / title | Anton or Bebas Neue | 96–130 px | Uppercase, white, 2–3 lines max, dark stroke/shadow |
| Caption / body | Montserrat ExtraBold or Inter Bold | 44–64 px | 3–6 words per line |
| Metric / counter | JetBrains Mono Bold or Montserrat ExtraBold | 40–60 px | Tabular numbers, colored per role |
| Pill label | Inter Bold | 28–36 px | White text on colored rounded pill |
| Attribution | Inter Regular | 22–26 px | `#9AA7BD`, visible but quiet |

Rules:

- Title/caption lives in the **upper third** or **lower third**, never over the key route detail.
- Max 2 lines of hook text at once; max 3 active text blocks total (title, metric, caption).
- White text always gets a dark stroke/shadow; never thin weights over map.
- Indonesian copy: casual, concrete, numbers spelled as digits (`0`, `121 km`, `100 warteg`).

### Layout (1080 × 1920)

```
┌──────────────────────────────┐  y=0
│ top safe 180px               │
│ [RUTE ABSURD #01]  [metric]  │  y=180–300
│                              │
│         HERO MAP             │  y=300–1250
│   full-bleed, key action     │  (55–65% of height)
│   inside center 70%          │
│                              │
│  HOOK / CAPTION (2 lines)    │  y=1250–1560
│                              │
│ bottom safe 320px            │
│ caption/attribution          │  y=1600–1800
└──────────────────────────────┘  y=1920
```

- Keep right 120 px clear of text (TikTok buttons).
- Hero map should fill the frame edge-to-edge for Style A/B; Style C uses padded cards.
- Only one map panel in single-route episodes; two stacked panels in algorithm comparisons (split 45/45 with 10% gap).

### Line & marker weights

- Route glow: 26–34 px blurred accent underneath + 12–16 px accent + 5–7 px white core.
- Final path: gold/yellow 14–18 px + white core 5–6 px.
- Explored fill: cell or region at 70–85% opacity.
- Region outline: white 3–4 px.
- Pins: 28–36 px radius with white ring; start green, end red.
- Vehicle marker: 18–24 px dot/triangle + subtle shadow; rotates with heading.

---

## 4. Hook templates that match the top performers

Use a familiar anchor + conflict in the first frame:

| Template | Example | Evidence |
| --- | --- | --- |
| Algorithm behind familiar app | "Algoritma di balik Google Maps" + blue exploration | 53M |
| Algorithm battle | "Nearest Neighbor vs 2-opt" split-screen; distance counter drops | 2.3M / 1.8M / 11M |
| Scale / comparison | "Rute tercepat ke semua warteg: 140 km vs 121 km" | 4.7M / 573K |
| What-if crossover | "Kalau rute ini dipakai di Jakarta..." / familiar × local | 1M / 4.1M |
| Local list / administrative | "Semua warteg di Jakarta" / cutout map | 1.5M |
| Absurd constraint | "Ke Banyuwangi tanpa belok kiri" + loops | UPS 2.4M + turn-constraint concept |

Titles to avoid: `TSP Visualization`, `Dijkstra Algorithm Explained`, `Traveling Salesman Problem` — low-view math framing. Prefer: `Rahasia rute terpendek Google Maps`, `Rute tercepat ke semua warteg`, `Aku coba ke Banyuwangi tanpa belok kiri`.

---

## 5. Motion rules

| Timing | Rule |
| --- | --- |
| 0.0–0.5s | Hero map + hook text already visible; no logo, no fade-from-black |
| 0.5–2.0s | Motion starts immediately: route begins drawing / explored fill blooms / spaghetti route flashes |
| Every 2–3s | Visual change: zoom punch, counter update, split-screen reveal, route segment switches |
| Cuts | 1.5–2.5s average; map never static for >2s |
| Counter updates | Spring/odometer, 300–500ms; number color pops gold on improvement |
| Camera | Continuous follow or slow drift; 300–500ms ease on zoom punches; zoom out at reveal |
| Comparison panels | Stay in sync; reward = one panel finishing visibly sooner |
| Final 3–5s | Zoom out to clean final map + 1–2 stat chips + CTA question |

Specific beats:

- **TSP/2-opt:** show tangled nearest-neighbor route + high km → 2-opt swaps animate → distance number rolls down → final route glows.
- **Dijkstra/A*/SSSP:** blue visited fill expands, gold path draws; two panels show visited-count difference (`cells visited: 1802 vs 492`).
- **Turn-constraint:** loop the car around blocks; `BELOK KIRI: 0` counter frozen; `BELOK KANAN` ticks up; slow zoom on worst loop.
- **Route-to-every:** gold heat/dot density accumulates across city; stats card at top counts stops/km; finish on full glowing network.

---

## 6. Thumbnail / cover formula

1 hero map + 1 huge text (≤6 words) + 1 curiosity device.

- Text in white with dark stroke; optional red box around the question.
- Curiosity device: question mark, curved arrow, number (`0`, `121 km`, `100 warteg`), flag/icon.
- High contrast at thumbnail size; avoid tiny labels and busy UI.
- Examples: `RAHASIA GOOGLE MAPS`, `100 WARTEG, 1 RUTE`, `TANPA BELOK KIRI`, `JAKARTA = NEGARA APA?`, `121 km vs 140 km`.

---

## 7. Do / Don't

**Do**

- Open on map action, not a title card.
- Use dark map + neon route/explored state for algorithm content.
- Name the familiar thing before the math term.
- Show a comparison whenever possible (before/after or A vs B).
- Put live counters on screen: km, stops, turns, cells visited.
- Keep 1 hero map, 2–3 text blocks, ≤3 accent colors.
- Use Indonesian local anchors: Jakarta, warteg, Banyuwangi, Trans-Jawa, GTA/Google Maps crossover.
- Keep attribution visible or in caption.

**Don't**

- Don't use acronym-only hooks (`TSP`, `VRP`, `SSSP`).
- Don't use pastel routes or low-contrast text over satellite.
- Don't show a static map for more than 2 seconds.
- Don't clutter with >5 labels or full POI noise.
- Don't open with a 3D globe flythrough before showing the conflict.
- Don't rely on voice-over to carry meaning; captions must work muted.

---

## 8. Quick checklist per episode

- [ ] Style chosen: A dark algorithm / B satellite local / C bright infographic
- [ ] Hook text ≤6 words, visible in frame 1
- [ ] Familiar anchor named before math term
- [ ] Comparison or live metric visible
- [ ] Route/explored accent colors match tokens
- [ ] Counters animate; distance/stop/turn stats present
- [ ] Cut cadence ≤2.5s; no static >2s
- [ ] Thumbnail passes 1-map + 1-text + 1-curiosity check
- [ ] Captions readable muted; attribution present
