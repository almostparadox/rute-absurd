# Visual Hooks & Short-Form Visual System

> Canonical look/color/type tokens live in [`design-guideline.md`](design-guideline.md) and [`../video/design-tokens.json`](../video/design-tokens.json). This file covers storytelling and beats.

Goal: maps that stop the scroll and stay readable on a phone. The route is the story; everything else is support.

## Format

- **Canvas:** 1080 × 1920, 30 fps, 30–50 seconds.
- **Safe zones:** keep key text out of the top ~220 px, bottom ~320 px, and right-side TikTok button column.
- **One idea per video.** If it needs three explanations, split it into three episodes.

## Visual system

| Element | Choice |
| --- | --- |
| Map style | Dark, dim basemap: charcoal land, thin gray roads, no POI clutter |
| Route line | Bright neon (yellow `#FFE600` or cyan) core + white inner stroke + soft glow |
| Stops | Small white dots; start pin green; end pin red |
| Vehicle | Simple dot/triangle or top-down car icon rotating with heading |
| Counters | Big bold chips: `KM`, `BELOK KIRI`, `WARTEG`, `STOP` |
| Fonts | Anton / Bebas Neue / Montserrat ExtraBold for hooks + counters |
| Brand chip | Small `RUTE ABSURD #01` tag in a fixed corner |
| Attribution | `© OpenStreetMap contributors` visible in-frame or in caption |

Keep the palette and layout identical across episodes so the channel becomes recognizable.

## Motion rules

- **Progressive route draw:** route grows with the vehicle; never show the full answer in the first second unless the hook is the tangled route.
- **Camera follow:** tight zoom while moving, slight look-ahead; zoom out at the reveal to show how absurd the scale is.
- **Speed ramp:** fast on boring highways, slow-mo/zoom on loops, swaps, and detours.
- **Live counters:** numbers tick up/down; use spring/odometer animation when a distance drops.
- **Pattern interrupt every ~5s:** zoom punch, split-screen, counter drop, cut to route comparison.
- **Cuts every 1.5–2.5s** on the beat. Never let the map sit still for 3+ seconds.

## Hook formula

Frame 1 should contain **conflict + map + text**. No intro, no logo animation, no "Halo guys".

Hook line patterns:

- "Aku coba [absurd goal] dan hasilnya [shocking number]."
- "[Normal thing] tapi [weird constraint]."
- "Kenapa rute ini [absurd visual]?"
- "Aku datangi [N] [tempat] cuma dalam [X] km."
- "Ternyata 3 kali belok kiri = belok kanan."

Always open a loop: question in the hook, answer in the last 5 seconds.

## Storyboard — Episode 1: TSP warteg (≈40s)

| Time | Visual | Text / VO |
| --- | --- | --- |
| 0–2s | Tangled route flashes over Jakarta | "Aku datangi 100 warteg di Jakarta. Rute pertama… ngawur." |
| 2–8s | Nearest-neighbor route draws stop by stop; counter climbs | `140.6 km` — "Ini rute algoritma paling sederhana." |
| 8–12s | Cut/split screen; route ghosts | "Tapi bisa nggak lebih pendek?" |
| 12–30s | 2-opt untangles route; swap ticks; zoom on fixed crossings | Counter drops `140.6 → 121.0 km` |
| 30–36s | Zoom out to clean final route | `100 warteg · 121 km · 13.9% lebih pendek` |
| 36–40s | End card / next map | "Kota mana selanjutnya?" |

## Storyboard — Episode 2: Jakarta → Banyuwangi tanpa belok kiri (≈45s)

| Time | Visual | Text / VO |
| --- | --- | --- |
| 0–2s | Route loops around a Jakarta block | "Ke Banyuwangi, tapi belok kiri dilarang." |
| 2–8s | Car starts; counter `BELOK KIRI: 0` | "Harusnya gampang. Ternyata…" |
| 8–25s | Map follows car through absurd loops; right-turn counter climbs | `BELOK KANAN: 241`, `LOOP: 17` |
| 25–35s | Zoom on worst detour; compare with normal route | Normal 1.000 km vs absurd X km |
| 35–42s | Full Java map fly-out | "3 kali belok kiri = belok kanan." |
| 42–45s | End card | `Belok kiri: 0` + total km |

## Retention checklist

- [ ] Hook visual and text readable in the first frame
- [ ] No dead air; map always moving or transforming
- [ ] At most 2–3 stats on screen at once
- [ ] Reveal happens before second 35
- [ ] End with a question or next-episode tease
- [ ] Cover image = route shape + huge text
- [ ] Works muted (burned-in captions)

## Implementation notes (Remotion + MapLibre)

- Precompute route/tour GeoJSON + stats JSON in `routing/`; video only reads them.
- Interpolate vehicle position and camera per frame from a single `progress` value so renders are deterministic.
- Route reveal: use `line-gradient` / dash offset or animated GeoJSON slice by distance.
- Vehicle rotation: interpolate bearing from adjacent route segments.
- Glow: draw route line twice — blurred/wide underneath, white core on top.
- Counters: Remotion spring/`interpolate` tied to route progress or scene time.
- Tile source: MapTiler / Mapbox / Protomaps; keep attribution on screen.
- Render a 5-second test clip before every full render.
