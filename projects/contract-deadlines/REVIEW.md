# REVIEW — Contract deadlines (vertical Short)

- `hyperframes check`: 0 errors. Remaining warnings are accepted:
  - TikTok/Reels left-edge band (x < 80) on panel text; the YouTube Shorts band (x 48–888, y 288–1248) is clear except node labels while the camera moves inside the clipped workflow view.
  - Small EXAMPLE / label text (20–24 px) is labelling, not reading text.
  - Canvas labels behind the deal card are flagged for contrast/occlusion; layering is intended.
- Snapshots reviewed at every beat (26 frames). Fixed after review:
  - The clock card overlapped the first deal row in the hook: rows moved down 32 px.
  - A sliver of canvas text showed under the deal card in the workflow: card extended to the view's bottom edge.
  - The roofer in the ending sat against the fact text and had a hammer that read as a grey slab: moved lower on the roof, hammer removed.
  - The iris at the turn uses a scaled circle (transform), not an animated clip-path.
- Key text sits in y 296–1140 and x 48–888. Captions at y 1150–1240. Characters below y 1380 (the roofer is scenery at y ~600–720).
- Word times: Whisper model not available (huggingface.co blocked), so word times were estimated inside measured line times (build/est_words.py).
- Loudness (scripts/mix_short.py, measured with ffmpeg ebur128): −16.0 LUFS integrated, true peak −1.6 dBFS. No music (assets/music/ missing).
- Not checked by ear: "C R M", "forty-page", "Nina"; effect levels under the voice.
