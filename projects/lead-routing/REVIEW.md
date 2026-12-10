# REVIEW — Lead routing (vertical Short)

- `hyperframes check`: 0 errors. Remaining warnings are accepted:
  - TikTok-only left-edge band (x < 80) on panel text. The YouTube Shorts and Reels bands are clear.
  - Node labels are outside the safe zone only when the camera moves them off-screen, inside the clipped workflow view.
  - Contrast flags come from labels sampled behind the record card.
  - Node label overflow inside the canvas is by design.
- Fixed after the snapshot review:
  - The turn's flood showed from frame 0, because of immediateRender in fromTo.
  - Section titles were clipped at the top of the workflow view.
  - The EXAMPLE WORKFLOW chip overlapped the section titles.
  - The pull-back now starts after the record card leaves.
  - Short holds were lengthened: the team chat panel and "Owner and notes saved".
- All key text sits in y 288–1248 and x 48–888. Captions sit at y 1150–1240.
- Loudness, measured with ffmpeg ebur128 after two-pass loudnorm: −16.0 LUFS integrated, true peak −1.3 dBFS.
- Not checked by ear: pronunciation of "Carmen's", "C R M" and "nine fourteen"; effect levels under the voice.
