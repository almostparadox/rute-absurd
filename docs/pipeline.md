# Idea-First Pipeline

The operator's only job is to **provide the idea**. Everything else should be reproducible from the repo: routing, stats, script, Indonesian TTS narration, visuals, render.

## Stages

```
ideas/<slug>.md
      │
      ▼
routing/ script  ──►  public/routes/<slug>.geojson
                      public/routes/<slug>.stats.json
      │
      ▼
video/scripts/<slug>.json  (per-sentence Indonesian script)
      │
      ▼
TTS (Azure / ElevenLabs)  ──►  public/audio/<slug>/*.wav
      │
      ▼
Remotion scene  ──►  out/<slug>.mp4
      │
      ▼
caption + publish checklist
```

## Contracts

| Artifact | Path | Produced by |
| --- | --- | --- |
| Idea brief | `ideas/<slug>.md` | Operator (template provided) |
| Route / tour | `video/public/routes/<slug>.geojson` | Routing script |
| Stats | `video/public/routes/<slug>.stats.json` | Routing script |
| Script | `video/scripts/<slug>.json` | Script generator / manual |
| VO audio | `video/public/audio/<slug>/*.wav` | TTS script (planned) |
| Render | `out/<slug>.mp4` | Remotion |

## What the operator provides

Only the idea brief — see [`ideas/_template.md`](../ideas/_template.md):

- working title / hook
- problem type (TSP, shortest path, turn constraint, etc.)
- region / start / end / constraints
- why it is interesting or funny
- any data notes

Everything else (routing code, stats, visual, Indonesian AI voice-over, captions) is the pipeline's job.

## Planned automation scripts

- `routing/run_idea.py <slug>` — dispatch to the right experiment based on idea metadata
- `video/scripts/tts_generate.py` — read script JSON → per-sentence WAV + durations
- `video/render.sh <slug>` — Remotion render → `out/<slug>.mp4`
- `video/make_captions.py` — audio durations + script → `.srt`

## Current gaps

- [ ] Real OSM data + road-distance matrix
- [ ] Remotion project scaffold
- [ ] TTS integration script (start with Azure `id-ID-ArdiNeural` / ElevenLabs)
- [ ] Caption generator
- [ ] One-click render command
