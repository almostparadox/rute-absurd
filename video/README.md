# Video pipeline (planned)

Not set up yet. Planned stack: **Remotion + MapLibre GL JS**, rendered to 1080 × 1920 MP4.

## Planned setup

```bash
cd video
npx create-video@latest
npm install remotion @remotion/cli @vis.gl/react-maplibre maplibre-gl
npm run dev
```

## Inputs from routing

- `public/routes/<episode>.geojson` — route line, tour, or route tree + stats
- `public/routes/<episode>.stats.json` — distance, turn counts, algorithm comparison, duration

See [`../docs/visualization.md`](../docs/visualization.md) for scene and overlay notes.
