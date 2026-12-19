# Rute Absurd

> Map optimization & routing-puzzle visualizations from Indonesia, built for short-form video.

**Rute Absurd** is a code + content lab that turns routing and optimization problems into absurd, satisfying maps: TSP routes to every warteg in Jakarta, crossing Java without turning left, shortest-path trees, and other "why is this route like that?" experiments.

## Content pillars

- **TSP / optimization** — e.g. *visit every warteg in Jakarta*: nearest-neighbor → 2-opt → optimal, with distance counters and route comparisons.
- **Turn-constrained routing** — e.g. *Jakarta → Banyuwangi tanpa belok kiri*, only-left vs no-left.
- **Shortest-path trees / isochrones** — e.g. *shortest path from one point to every warteg* (fan-out tree, not TSP).
- **Routing explainers** — UPS right-turn routing, "3 lefts = 1 right", road-network quirks.

Details and hooks in [`docs/content-plan.md`](docs/content-plan.md).

## Idea-first workflow

**The operator only supplies the idea.** Drop a brief in [`ideas/`](ideas/) using [`ideas/_template.md`](ideas/_template.md); the pipeline handles routing, stats, script, **Indonesian AI voice-over** (no self-recording), visuals, and render. See [`docs/pipeline.md`](docs/pipeline.md).

- Evidence-based design guideline: [`docs/design-guideline.md`](docs/design-guideline.md) (research snapshot of top-viewed map/algorithm Shorts)
- Storytelling & hooks: [`docs/visual-hooks.md`](docs/visual-hooks.md)
- Indonesian dubbing / TTS: [`docs/voiceover.md`](docs/voiceover.md)

## Status

Scaffold / research phase. Everything runs on the Python standard library so far.

| Path | What's inside |
| --- | --- |
| `ideas/` | Idea backlog + brief template (operator fills this) |
| `docs/` | Content plan, TSP notes, routing rules, visual hooks, Indonesian voice-over, pipeline, visualization stack |
| `routing/` | Turn classification + synthetic grid demo + TSP demo (nearest neighbor + 2-opt) |
| `video/` | Notes + `design-tokens.json` for the Remotion + MapLibre + TTS render pipeline (to be built) |

## Quickstart

### TSP demo — synthetic wartegs in Jakarta

```bash
cd routing
python tsp_demo.py --n 40 --seed 42
python tsp_demo.py --n 80 --seed 7 --out out/tour.geojson
```

Prints nearest-neighbor vs 2-opt tour length and writes a GeoJSON with the warteg points and optimized tour.

### Turn-constrained routing demo — synthetic grid

```bash
cd routing
python grid_demo.py --mode only_left
python grid_demo.py --mode no_left
python grid_demo.py --mode only_left --out out/demo.geojson
python count_turns.py out/demo.geojson
```

`only_left` forces the "three lefts make a right" style detour; `no_left` takes the direct turn.

## Roadmap

- [ ] Curate real warteg POI dataset for Jakarta (OSM / Foursquare OS Places / manual)
- [ ] Road-distance matrix via OSRM/Valhalla + TSP on real wartegs
- [ ] Compare nearest neighbor, 2-opt, OR-Tools, LKH; render the improvement as a video
- [ ] Build Java OSM edge-based graph for Jakarta → Banyuwangi "tanpa belok kiri"
- [ ] Shortest-path tree visualization for warteg fan-out
- [ ] Remotion + MapLibre vertical video render
- [ ] Indonesian TTS integration (Azure `id-ID-ArdiNeural` / ElevenLabs) + caption generator
- [ ] Publish first episode

## Data & attribution

- Map data © OpenStreetMap contributors, available under the [Open Database License](https://www.openstreetmap.org/copyright).
- Any rendered map must keep proper OSM / tile-provider attribution.

## License

Code is MIT-licensed — see [`LICENSE`](LICENSE).
