# Indonesian Voice-Over / Dubbing

**Operating assumption:** the creator does **not** record voice-overs. The operator supplies the *idea*; the pipeline generates Indonesian narration with TTS. Scripts and voice settings live in the repo.

## Recommended stack

| Option | Use it for | Notes |
| --- | --- | --- |
| **Microsoft Azure AI Speech** — `id-ID-ArdiNeural` (male), `id-ID-GadisNeural` (female) | Default budget AI narrator | Natural Jakarta Indonesian, SSML rate/pitch, generous free tier; good starting point |
| **ElevenLabs** | Premium AI narrator / voice clone | Natural, emotional, Indonesian supported; add pronunciation dictionary for local names; paid |
| **Google Cloud TTS** — id-ID WaveNet/Neural2/Chirp | Alternative AI narrator | Good quality, slightly assistant-like |
| **Local providers** — Prosa.ai, Kata.ai, Bahasa.ai | Most authentic local pronunciation | Commercial/sales-led; worth it if monetized |
| **Open-source** — `facebook/mms-tts-ind` etc. | Offline prototyping only | Robotic; not for published episodes |

**Default choice:** start with **Azure `id-ID-ArdiNeural`** for speed and cost; test **ElevenLabs cloned stock voice** against it on the same 40s script and pick by ear. Check current prices/free tiers and platform AI-disclosure rules before publishing.

## Script style (Bahasa Indonesia casual)

- Short sentences, 8–12 words each.
- Pick one register and keep it: `gue` for Jakarta/TikTok casual, `aku` for broader Indonesia.
- Write numbers as spoken words if TTS misreads: *"seratus empat puluh kilometer"*.
- Hook is the first sentence; no intro greetings.
- End with a question or CTA.
- Keep VO to ~90–110 words for a 45s short.

### Script skeleton

```
HOOK:    [1 sentence, conflict + number]
SETUP:   [1–2 sentences: what we are mapping / what rule]
TURN:    [1 sentence: "Tapi..." / "Ternyata..."]
PAYOFF:  [1–2 sentences: result + comparison]
CTA:     [1 question]
```

## Generation workflow (no self-recording)

1. Idea lives in `ideas/<slug>.md` with a script outline.
2. Expand into per-sentence script in `video/scripts/<slug>.json`:
   ```json
   [
     {"scene": "hook", "text": "Aku datangi 100 warteg di Jakarta."},
     {"scene": "hook", "text": "Rute pertama... ngawur."}
   ]
   ```
3. Generate TTS **per sentence** (not one long blob) so clips align to scene beats and mispronunciations can be regenerated individually.
4. Save WAV files under `video/public/audio/<slug>/` + durations JSON.
5. Add pronunciation dictionary entries for: `Banyuwangi`, `warteg`, `Trans-Jawa`, `Jakarta`, local place names.
6. Burn Indonesian captions (`.srt`/Remotion captions) — most viewers watch muted.
7. Mix: voice prominent; music ducked −18 to −22 dB under VO; master around −14 LUFS.
8. If using cloned/synthetic voice on monetized platforms, follow platform AI-disclosure rules.

## Voice direction

- Pace: energetic but clear; short pauses between sentences.
- Emotion: curious/amused, not news-anchor flat.
- Avoid over-stylized "influencer" intonation; keep it conversational.
- Pronounce loanwords naturally (routing → "ruting", TSP spelled out or "traveling salesman").

## Future option: own voice

If the creator ever records, the same per-sentence clip structure works: phone mic in a quiet/blanket-covered room, cleaned with Adobe Podcast Enhance or ElevenLabs Voice Isolator. The pipeline does not depend on it.
