# REVIEW — Tenant repair requests sorted by urgency (vertical Short)

- `hyperframes check`: 0 errors (91 warnings, accepted, same set as listing-questions / contract-deadlines):
  - TikTok/Reels left-edge band and node labels / section titles while the camera moves inside the clipped workflow view.
  - Small EXAMPLE / label text (18–24 px) is labelling, not reading text.
  - Canvas labels passing behind the tenant card are flagged for contrast; layering is intended (data-layout-allow-overlap).
  - "Leak · waiting 5 h 8 m" holds ~1.6 s before the turn; it lands on the spoken word.
- Snapshots reviewed at every beat (29 frames + 4 re-checks). Fixed after review:
  - Old way: a 6th thread row overlapped the EXAMPLE THREAD label (check error) - row removed.
  - Old way: the work-order panel replaced the thread before the reading bar reached the Unit 3B leak; typing now starts on "and start calling".
  - Ending: the toolbox handle touched the plumber's chin; toolbox lowered.
  - Hold times: leak card at the turn, "Done. Water is off." and "On-call plumber arriving 8:15 AM" brought in earlier.
- Key text sits in y 296–1140 and x 48–888. Captions at y 1150–1240. Characters below y 1400.
- Toon kit: new hairStyle "bob" (shoulder-length, wavy ends) and a "freckles" option (build/toon.js).
- Word times: Whisper model not available (huggingface.co blocked), so word times were estimated inside measured line times.
- No music (assets/music/ missing). Final mix with scripts/mix_short.py --turn 15.84: −16.0 LUFS integrated, true peak −1.6 dBFS (measured).
