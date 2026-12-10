# Review: Open-house follow-up (OpenHouseFollowUp.mp4)

1920×1080, 30 fps, H.264 + AAC 48 kHz stereo, 56.4 s.

| Check | Result |
|---|---|
| `hyperframes check` | 0 errors. Warnings kept on purpose: small UI type inside the CRM/tablet/node mock-ups (texture, not reading text); camera world "escapes" its parent (intended); two contrast hits are text hidden under the record card / tablet footer. |
| Beats snapshotted | 0:01.2–0:56.1, every beat (two passes) and each fix re-checked. |
| Captions | Whisper word times aligned per line; hand-marked 1–3 word chunks; one cyan keyword per chunk at most. |
| Loudness | −16.0 LUFS integrated, −1.3 dBFS peak, LRA 2.5 LU (ffmpeg ebur128, measured, not listened to). |
| Rules | No brand/app names; no CTA; no "we built"; no stats; all example data labelled EXAMPLE. |

Known gaps: no music bed (no music source on this machine; needs HeyGen sign-in for the catalog or a supplied track).
Weakest shot: the payoff overview (0:42–0:44), where node labels are too small to read; the run counter carries it.

Rebuild: voice.py → transcribe.py → build.py → `hyperframes render` → loudnorm two-pass (see conversation / VIDEO_LOG).
