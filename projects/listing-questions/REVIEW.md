# REVIEW — Listing questions answered from the documents (vertical Short)

- `hyperframes check`: 0 errors. Remaining warnings are accepted (same set as contract-deadlines):
  - TikTok/Reels left-edge band (x < 80) on panel text; the YouTube Shorts band (x 48–888, y 288–1248) is clear except section titles
    and node labels while the camera moves inside the clipped workflow view.
  - Small EXAMPLE / label text (19–24 px) is labelling, not reading text.
  - Canvas labels behind the buyer card are flagged for contrast/occlusion; layering is intended (data-layout-allow-overlap).
  - "Unanswered · 1 h 55 m" and Maya's "booked a tour" message hold ~1.5 s before the turn; they land on the spoken word.
- Snapshots reviewed at every beat (26 frames + 12 re-checks). Fixed after review:
  - Hook: the question bubble covered the listing address. Listing card made shorter, EXAMPLE LISTING moved into its header bar,
    bubble moved down, EXAMPLE DOCUMENT label moved clear of the bubble.
  - Old way: the HOA rules page appeared late (the pause detection put "Later," over most of the line). Word times for L5 and L17
    now use hand-checked pauses (OVERRIDE in build/est_words.py).
  - Old way: the laptop covered the agent's mouth; laptop lowered.
  - Workflow: the camera reached "Reply on Listing Page" before "AI Write Answer + Page" had executed; the move now waits for it.
  - Ending: the picket fence sat behind the captions; fence moved below the caption band.
- Node label "If Not in Documents: Text Agent" shortened to "If Not Found: Text Agent" (was past the Shorts right edge when zoomed).
- Key text sits in y 296–1130 and x 48–888. Captions at y 1150–1240. Characters below y 1380.
- Toon kit: new hairStyle "bun" and an "earrings" option (build/toon.js) for this video's agent.
- Word times: Whisper model not available (huggingface.co blocked), so word times were estimated inside measured line times.
- No music (assets/music/ missing). Banned effects (riser, whoosh-cinematic) removed from this project's assets.
