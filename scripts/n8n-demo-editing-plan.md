# n8n Demo: Editing Plan

Target: YouTube landscape · 1920 × 1080 · 30 fps · H.264 + AAC MP4 · ≈ 8:35 (structure-only) or ≈ 10–11 min (with extra footage)
Project folder: `projects/n8n-workflow-demo/` (new). **Not touched:** `projects/lead-engine/`, `raw-footage/`, the existing voice and timing files, the existing compositions, and the global CLAUDE.md.

## 1. Source preparation (FFmpeg, read-only on the raw file)

| Output (in `projects/n8n-workflow-demo/assets/`) | How |
|---|---|
| `canvas_clean.mp4` | Source 5.683–106.583 s, crop `1554:874:290:132`, scaled to 1920×1080 with lanczos, 60→30 fps, H.264 CRF 16, **no audio** (source audio is only clicks) |
| `seg_*.mp4` | The live segments listed in the storyboard, cut from `canvas_clean.mp4` (exact frames) |
| `overview_4x.mp4` | Kept live pans concatenated (idle holds removed), then 4× speed |
| `stills/S01–S14.png` | Same crop and scale as above, PNG, from the stills timestamps |
| `thumbs/stage1–7.png` | Crops from the stills, used only in the overview map |

Raw footage is only ever read. The existing scripts already refuse to write into `raw-footage/`.

## 2. Composition structure (HyperFrames 0.10.25 + GSAP)

Mirrors the lead-engine layout (`hyperframes.json`, `compositions/`, `build/`) as a **new copy** in the new project. Nothing is imported or edited in lead-engine.

- `build/script.json`: one entry per sentence: `caption` (on screen, exact spelling) and `tts` (what Kokoro is given), plus `gap_after`. This is the lead-engine format.
- `build/build.py`: copied and adapted from lead-engine. `audio` runs Kokoro → faster-whisper and writes `build/timing.json`; `compose` writes `captions.html` and the beat timings.
- `compositions/footage.html`: the base layer, which shows the stills and live segments with GSAP-driven pan/zoom (`transform: scale/translate` on the real image or video).
- `compositions/overlays.html`: highlight boxes, path arrows, travelling dots, callout magnifiers and labels. They are positioned in source-pixel coordinates measured from the stills.
- `compositions/map.html`: the 7-stage overview map, built from the real thumbnails.
- `compositions/captions.html`: word-synced captions.

I'll read the installed `hyperframes` skill before writing any composition (Phase 5).

## 3. Visual language

| Element | Spec |
|---|---|
| Typography | Inter (or the font already used in lead-engine), 600 weight for labels, 500 for captions. One family only. |
| Node highlight box | 3 px rounded rectangle (radius 14 px), colour #FF6D5A (close to n8n's accent), outer glow 12 px at 35%. Draws on in 10 frames, never flashes. |
| Inactive-area dim | Everything outside the focus box darkened to 55%, so the real node stays fully visible |
| Data-flow arrow / dot | 4 px stroke drawn along the **real connection line** traced from the still; a 10 px dot travels at about 1 node per 0.6 s |
| Branch colours | Main path #FF6D5A, fallback / no-email path #4FC3F7 (stage 6 only) |
| Callout magnifier | 2.2× circular or rounded crop of the real pixels (e.g. "POST: https://api.apify.com/v2…") with a 2 px border. Real pixels only. |
| Labels | Dark pill (#111 at 85%), white text 30 px, placed beside the node and never over it |
| Lower-third (scope note) | Small, top-left, 24 px. Shown in §4, then once per stage for 2 s ("Settings not shown"). |
| Zoom limits | Max effective 2.5× source pixels on stills. S05/S06 (the recorded zoom) are used for close-ups of stages 3–4, where labels are largest. |
| Motion | GSAP `power2.inOut`, moves of 0.8–1.2 s, no bounce, no shake, no 3D. Pans hold still while the VO names a node. |

## 4. Transitions

- Default: a hard cut at the end of a sentence.
- Between stages: 8-frame cross-dissolve, or the real live pan segment from the recording, which is the most honest transition.
- Map → stage: zoom-through from the stage's map box into the matching still.
- No wipes, spins, glitches or light leaks.

## 5. Captions

- Source text = `caption` field in `script.json` (exact node names, real spelling "Deligence", "Airtable").
- Timing = faster-whisper word timestamps on the generated voice, aligned with `difflib` as in the lead-engine `build.py`.
- Style: bottom-centre, max 2 lines, max ~42 characters per line, white on a 70% black box. The current word is emphasised by weight, not by colour flashes. Node names in captions are set in **bold**.
- Captions move up automatically when a highlight sits in the bottom 20% of the frame.

## 6. Audio

- **Voice:** Kokoro via `scripts/tts.py`. Voice: `am_fenrir` (used in lead-engine) or `af_heart` (the tts.py default). I'll render one paragraph in each for you to choose. Speed 0.95.
- Pronunciation substitutions in `tts` only: Deligence → "Delligence", Airtable → "Air-table", api.apify.com → "api dot apify dot com", n8n → "n-eight-n" (to be tested).
- **Music:** recommend **none**, or a very quiet bed (−32 LUFS under the VO) only if the long stills feel dead in the preview. Any track must be license-clear and local; none is installed now, so adding one is your call.
- **SFX:** none installed. If you want them: a soft tick when a highlight box draws (−30 dB), a gentle whoosh on stage transitions only. I'll only add them if you supply files or approve sourcing them.
- **Mix:** `scripts/final_mix.py`, loudness-normalised to −14 LUFS integrated, −1.5 dBTP peak (its defaults).
- The source recording's audio is not used (it is silence plus clicks).

## 7. Supplementary footage

Superseded by the full shot list at `projects/n8n-workflow-demo/analysis/supplementary-shot-list.md` (parts A–E: setup, all 48 node configurations, execution branches, Airtable results, the 3 confirmations). The original recording remains the source for the workflow overview and the canvas walkthrough. The new footage gets its own cleanup map before editing.

## 8. Quality control checklist (before final render)

1. Every footage reference in `script.json` and the compositions resolves to a file in `assets/`.
2. 48/48 node names: grep the captions against the node list in `analysis/workflow-analysis.md`.
3. Every [I] statement is spoken as an inference; no settings or outputs are described that are not shown.
4. VO timing: no caption on screen more than 0.15 s off its word, and no highlight lagging the spoken node name by more than 0.3 s.
5. Readability: every node a sentence names is ≥ 26 px label height on screen when named.
6. No browser chrome, taskbar, account name or URL bar in any frame.
7. Audio: −14 LUFS ±1, peak ≤ −1.5 dBTP, no clipping (ffmpeg `ebur128`, `volumedetect`).
8. Output: `ffprobe` confirms 1920×1080, 30 fps, H.264, AAC, and the expected duration.
9. `npx hyperframes@0.10.25 check` passes.
10. A low-res **preview render** goes to you for sign-off before the full-quality export to `output/`.
