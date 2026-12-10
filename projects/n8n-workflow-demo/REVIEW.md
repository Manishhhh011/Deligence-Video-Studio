# Review: AI Lead Generation Engine, n8n workflow explainer

Final file: `final/n8n-workflow-explainer.mp4` (1920×1080, 30 fps, H.264 High / AAC LC 48 kHz stereo, 3:58.9)

## Verification checklist

| Check | Result | How it was checked |
|---|---|---|
| Plays start to finish | Pass | Full decode with `ffmpeg -v error -f null`: no errors. 7,167 frames = 238.9 s, video and audio streams the same length |
| Audio in sync | Pass | Voice placed at 0.6 s as in the composition. Speech starts in the final mix match HyperFrames' own render audio within about 20 ms (e.g. 6.434 vs 6.436 s, 20.524 vs 20.531 s) |
| Captions match the narration | Pass | The final audio was transcribed with faster-whisper and compared with the caption text: 97.8% word match. The remaining differences are spelling only ("Air table", "15", "48") or Whisper mishearing product names ("Groc") |
| No black or blank sections | Pass | `blackdetect` (pix_th 0.05, 0.3 s) finds nothing. A stricter pass (pix_th 0.08) first flagged a 3.4 s near-empty stage map at 36.9 s, fixed by showing all five stages dimmed from the start; it now flags only the 0.43 s fade into that map. One deliberate ~0.2 s blank beat at the hook → problem cut. `freezedetect` (4 s) finds nothing |
| No personal information or credentials | Pass | All footage is cropped to the n8n canvas (crop 1554×874 at 290,132), which removes browser tabs, the URL bar, the taskbar and the account name. No node is opened, so no keys, credentials or code appear. Visible text: node names, the workflow title, and the n8n editor's own Apify request URLs under the node names (api.apify.com, no tokens) |
| Sample Airtable records labelled | Pass | "SAMPLE DATA · ILLUSTRATIVE ONLY" badge for the whole section, plus "Airtable-style mock-up" and "Fictional companies" in the table header. Example domains use `.example`. The draft card reads "SAMPLE DRAFT · not a real email · never sent" |
| No fictional execution shown as real | Pass | The run section has the amber banner "ILLUSTRATIVE WORKFLOW EXECUTION · not a recorded run · no real data" the whole time, uses no n8n UI, and shows no counts, timings or results. The narration says it is "not a recording of a real run" |
| Loudness | -14.1 LUFS integrated, -1.6 dBFS peak | `ebur128=peak=true` on the final file. Measured, not listened to |

## Content accuracy

- Every node named or highlighted exists in the real canvas. Highlights and drawn routes sit on the real still frames and follow the real connection lines.
- Hedged on purpose (still unconfirmed, see `analysis/workflow-analysis.md`):
  - Deligence Lead Search is called only "a second trigger".
  - Create spreadsheet is never explained.
  - The second Groq model is just "a Groq model".
- The video never says emails are sent. It says the workflow ends at Save Draft and a person decides.
- No call to action, no consultancy or booking mention, no company promotion. The real workflow title is shown as it appears in n8n.

## Craft notes

- No music or sound effects: there is no licensed music in the project and nothing was downloaded. Voice only.
- Weakest shot: the Stage 1 trigger close-up (about 0:47–0:52). The still is soft at 1.45× zoom, because the source recording is 1920 wide and the canvas was captured zoomed out.
- The real footage has no execution, configs or results, so the n8n sections rely on held stills with camera moves. They are kept short and driven by the narration.

## Rebuild

From the repo root:

```
.venv/bin/python projects/n8n-workflow-demo/build/build.py audio     # Kokoro voice + Whisper timing (only if script.json changes)
.venv/bin/python projects/n8n-workflow-demo/build/build.py compose   # scenes, captions, index.html
.venv/bin/python projects/n8n-workflow-demo/build/build.py srt       # final/captions.srt
.venv/bin/python projects/n8n-workflow-demo/build/write_docs.py      # narration script, storyboard, timeline
cd projects/n8n-workflow-demo && npx hyperframes@0.10.25 render -q delivery -o renders/n8n-workflow-demo_raw.mp4
zsh build/finalize.sh renders/n8n-workflow-demo_raw.mp4              # loudness + final mp4
```

## Revision 2026-12-10: review fixes

1. **Pauses removed.** Narration gaps were 0.42 s between sentences and about 0.9–1.4 s between scenes, with a 3 s tail. They are now 0.28 s / 0.5 s (longer natural pauses are trimmed) with a 1.5 s tail. Every scene also has a slow 4% push-in, so the picture never holds still. On the final file, `freezedetect` (1.8 s) finds no still holds (28 before) and `silencedetect` (0.7 s) finds no silence except the 1.5 s end. The length went from 3:58.9 to 3:48.5.
2. **Indeed not mentioned.** The narration line is now "From there, it searches for companies in places like LinkedIn job listings and Google Maps." The Indeed label, highlight and merge dot are removed, and the Apify zoom moved from the LinkedIn/Indeed column to Maps - Start Run. In wide shots of the real canvas the Indeed nodes are still visible as part of the recording, unlabelled.

Re-verified: full decode clean, 1920×1080 30 fps H.264/AAC, -14.1 LUFS / -1.4 dBFS, caption-vs-speech match 98%, "Indeed" absent from both the speech transcript and the captions.
