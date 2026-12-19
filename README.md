# Belok Kiri

> Routing experiments for absurd Indonesian maps & short-form video.

**Belok Kiri** is a code + content lab for map-based short videos (TikTok / Reels / YouTube Shorts) built on OpenStreetMap and open routing tools.

## Episode ideas

1. **Jakarta → Banyuwangi, tanpa belok kiri** — can you cross Java without making a single left turn?
2. **Jalur terpendek ke setiap warteg di Jakarta** — one starting point, every warteg, visualized.
3. **3 kali belok kiri = belok kanan** — why the "no left turn" challenge explodes into loops.
4. **Kenapa UPS jarang belok kiri?** — Indonesian explainer of the right-turn-only routing trick.

More detail in [`docs/content-plan.md`](docs/content-plan.md).

## Status

Scaffold / research phase.

| Path | What's inside |
| --- | --- |
| `docs/` | Content plan, routing rules, visualization stack |
| `routing/` | Turn classification helpers + runnable synthetic-grid demo (stdlib only) |
| `video/` | Notes for the Remotion + MapLibre render pipeline (to be built) |

## Quickstart (synthetic grid demo)

No dependencies needed — just Python 3.10+.

```bash
cd routing
python grid_demo.py --mode only_left
python grid_demo.py --mode no_left
```

`only_left` forces the classic "three rights make a left / three lefts make a right" style detour; `no_left` takes the direct turn. The demo writes a GeoJSON route you can inspect and feed to `count_turns.py`:

```bash
python grid_demo.py --mode only_left --out out/demo.geojson
python count_turns.py out/demo.geojson
```

## Roadmap

- [ ] Define turn rules (U-turn, forks, toll exits, Indonesia left-hand traffic)
- [ ] Build Java OSM edge-based graph (Jakarta → Banyuwangi)
- [ ] Compute first real "tanpa belok kiri" route + stats
- [ ] Collect warteg POI dataset for Jakarta
- [ ] Shortest-path tree / TSP heuristic for warteg episode
- [ ] Remotion + MapLibre vertical video render
- [ ] Publish episode 1

## Data & attribution

- Map data © OpenStreetMap contributors, available under the [Open Database License](https://www.openstreetmap.org/copyright).
- Any rendered map must keep proper OSM / tile-provider attribution.

## License

Code is MIT-licensed — see [`LICENSE`](LICENSE).
