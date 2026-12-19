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
- `scripts/<episode>.json` — per-sentence Indonesian script
- `public/audio/<episode>/*.wav` — AI-generated narration (no self-recording)

Narration uses TTS — start with Azure `id-ID-ArdiNeural` or ElevenLabs. See [`../docs/voiceover.md`](../docs/voiceover.md).

See [`../docs/visualization.md`](../docs/visualization.md) and [`../docs/visual-hooks.md`](../docs/visual-hooks.md) for scene and overlay notes.
