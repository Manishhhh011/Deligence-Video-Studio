# REVIEW — Post-showing voice memo (vertical Short)

- `hyperframes check`: 0 errors. Remaining warnings are accepted:
  - TikTok-only left-edge band (x < 80) on panel text; the YouTube Shorts band (x 48–888, y 288–1248) is clear.
  - Small EXAMPLE / label text (20–24 px) is labelling, not reading text; the memo card's small line is only seen while it shrinks into the first node.
  - Node labels and section bands outside the frame only when the camera moves them off-screen inside the clipped workflow view.
  - Canvas labels behind the record card are flagged for contrast; layering is intended.
- Fixed after the snapshot review:
  - The turn showed an empty light frame for about a second: the clock card now moves to the centre for the spin-back, then hands over to the voice-memo card.
  - Notepad lines were on screen too briefly (0.3 s): three lines, earlier, the fourth removed.
  - The buyer's 9:40 PM text arrived too late to read: it now lands on "into the CRM".
- Key text sits in y 296–1134 and x 48–888. Captions sit at y 1150–1240. Characters stay below y 1380.
- Word times: the Whisper model was not available (huggingface.co blocked), so word times were estimated inside the measured line times using the pauses in each line (build/est_words.py).
- Loudness, measured with ffmpeg ebur128 after two-pass loudnorm: −16.0 LUFS integrated, true peak −1.4 dBFS.
- Not checked by ear: pronunciation of "C R M", "six forty" and "must-haves"; the effects level under the voice.
