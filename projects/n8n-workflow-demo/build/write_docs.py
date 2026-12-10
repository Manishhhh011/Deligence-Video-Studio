"""Write the final narration script, storyboard and editing timeline into final/.

Times come from build/timing.json (Whisper-aligned voice) and build/scenes.json,
shifted by the voice lead-in, so they match the rendered video.
Run: .venv/bin/python projects/n8n-workflow-demo/build/write_docs.py
"""
import json
from pathlib import Path

P = Path(__file__).resolve().parent.parent
script = json.loads((P / "build/script.json").read_text())
timing = json.loads((P / "build/timing.json").read_text())
scenes = json.loads((P / "build/scenes.json").read_text())
LEAD = script["lead_in"]
FINAL = P / "final"
FINAL.mkdir(exist_ok=True)


def tc(s):
    m, s = divmod(s, 60)
    return f"{int(m)}:{s:05.2f}"


TITLES = {
    "hook": "Hook (Hook A, as approved)",
    "problem": "The problem",
    "meet": "Meet the workflow",
    "discover": "Stage 1: Find companies",
    "qualify": "Stage 2: Filter and qualify",
    "email": "Stage 3: Find an email (with the Hunter fallback)",
    "draft": "Stages 4 and 5: Draft a message, save the results",
    "run": "Illustrative workflow execution",
    "sample": "Sample data and sample draft",
    "close": "Conclusion",
}

VISUALS = {
    "hook": [
        "Real footage: privacy-cropped pan across the n8n canvas (raw 25.0-28.5 s), darkened.",
        "Kinetic type: \"Hours lost on / the wrong leads\", then \"48 nodes. One workflow. / AI decides who's worth it.\"",
        "Cut to real still S10; camera pushes in on the real node Needs Hunter (teal box) with the line \"No email? Watch this.\" and the label \"Needs Hunter / real node in the workflow\".",
    ],
    "problem": [
        "Plain dark stage, no n8n UI.",
        "Text: \"Finding companies is easy.\" / \"The hard part comes after.\"",
        "Card \"For every company, done by hand\": four rows tick in on the spoken words check, decide, find, write.",
        "The card shrinks into one tile; on \"hundreds\" 32 tiles fill the frame. Text: \"For a few, fine. For hundreds, a full-time job.\"",
    ],
    "meet": [
        "Real footage: the screen recording of the whole canvas, sped up, tagged \"Real workflow · screen recording, sped up\".",
        "Highlight on the real workflow title in the n8n header, label \"The real workflow / as named in n8n\".",
        "Simple box diagram: \"Each box does one job, then passes it on\"; label \"48 nodes in this workflow\".",
        "Stage map built from five crops of the real canvas: \"One workflow, five stages\".",
    ],
    "discover": [
        "Real still S01 with camera moves (every scene also has a slow 4% push-in so no shot sits still). Stage chip \"Stage 1 / Find companies\".",
        "Highlights on the two real trigger nodes and the Config node (described only as \"a schedule and a second trigger\"; the second trigger's type is not claimed).",
        "Highlights and labels on the LinkedIn and Google Maps branches (the Indeed branch is deliberately not mentioned or highlighted); zoom on the Maps - Start Run node, whose Apify call is visible, with \"Apify runs the scrapers in the cloud\".",
        "Card: \"A company that's hiring / is often a company that's growing.\"",
        "Dot travels the real Google Maps wait/check loop, label \"Still running? Wait, then check again\".",
        "Dots travel from the three Normalize nodes into Merge All Leads, label \"One merged list\".",
    ],
    "qualify": [
        "Real still S05: highlights on Combine, Get Existing, Keep New and Save New, with labels \"Compared with Airtable / companies already stored\", \"Already there? Dropped.\", \"New companies saved\". Short real zoom clip first.",
        "Card: \"No AI calls spent on companies you already have\".",
        "Real still S06: AI Qualify Lead with its Groq chat model, Structured Output Parser and Wait 15 sec; labels \"Groq language model\", \"Fixed answer structure\", \"15-second pause\"; a dot loops through the batch loop.",
        "Camera moves to Update Lead Score (\"Score written to Airtable\") and Qualified Only (\"Only qualified leads continue\").",
    ],
    "email": [
        "Real footage: short pan over the email section (raw 49.45 s on, 2x).",
        "Real still S08: coral route drawn along the real connection lines through Has Website?, Fetch, Extract and Email Found?; labels \"Website? Load the homepage\", \"Look for an email on it\", \"Found: moves on\".",
        "Teal routes for the two misses: \"No email on the site\" and \"No website at all\".",
        "Real still S10: both teal routes enter Needs Hunter, then Hunter Domain Search, Pick Hunter Contact and Hunter Found Email?; coral and teal routes converge on Lead With Email.",
    ],
    "draft": [
        "Real footage: short pan over the drafting section (raw 83.52 s on, sped up).",
        "Real still S14: highlights on Email Quality, Not Bad, AI Draft Email with its Groq model and output parser, and Wait; a dot loops.",
        "Chip changes to \"Stage 5 / Save the results\": highlights on Drafts Ready and Save Draft, then the end of the canvas.",
        "Labels \"Drafts saved to Airtable\" and \"The workflow ends here. / Nothing is sent.\"",
    ],
    "run": [
        "No n8n UI. Amber banner throughout: \"ILLUSTRATIVE WORKFLOW EXECUTION · not a recorded run · no real data\".",
        "Seven plain stations: Discover, Collect, Remove duplicates, AI qualifies, Find an email, AI writes a draft, Save to Airtable.",
        "A token labelled \"Sample lead\" moves through; a \"Duplicate\" ghost token drops away; at the email station it forks to Website or Hunter.",
        "Footnote: \"How the workflow works, step by step: an illustration only\". No counts, timings or results anywhere.",
    ],
    "sample": [
        "Badge throughout: \"SAMPLE DATA · ILLUSTRATIVE ONLY\".",
        "Airtable-style mock-up (not a screenshot, labelled \"Grid view · Airtable-style mock-up\" and \"Fictional companies\") with the three fictional rows supplied in the brief.",
        "Ring on row 3: \"No email found, so no draft: marked for review (sample)\".",
        "Table gives way to one email card headed \"SAMPLE DRAFT · not a real email · never sent\", to hello@novatech.example, signed \"[Your name]\".",
    ],
    "close": [
        "Real still S01 faded far back; the five-stage map lights up stage by stage on the spoken words.",
        "Heading \"Five jobs, one automated workflow\" and the line \"A person still decides what gets sent.\"",
        "End card: \"AI Lead Generation Engine / An n8n workflow, explained stage by stage\". No call to action.",
    ],
}

by_scene = {}
for s in timing["sentences"]:
    by_scene.setdefault(s["scene"], []).append(s)

total = scenes[-1]["start"] + scenes[-1]["duration"]

# ---- narration script
L = ["# Narration script: AI Lead Generation Engine (n8n workflow explainer)", "",
     f"Final, as voiced. Voice: Kokoro `{script['voice']}` at speed {script['speed']}. "
     f"Total video length {tc(total)}. Times are positions in the final video.", "",
     "Pronunciation spellings given to the voice (captions keep the normal spelling): "
     "n8n → \"N 8 N\", Apify → \"Appafy\", Groq → \"Grok\", Airtable → \"Air-table\".", ""]
for sc in scenes:
    name = sc["scene"]
    L += [f"## {TITLES[name]}  ({tc(sc['start'])} – {tc(sc['start'] + sc['duration'])})", ""]
    for s in by_scene.get(name, []):
        L.append(f"- `{tc(s['start'] + LEAD)}` {s['caption']}")
    L.append("")
(FINAL / "narration-script.md").write_text("\n".join(L))

# ---- storyboard
L = ["# Storyboard: AI Lead Generation Engine (n8n workflow explainer)", "",
     f"1920×1080, 30 fps, {tc(total)}. Every n8n image is the real screen recording or a still taken from it, "
     "privacy-cropped (browser tabs, URL bar, taskbar and account name removed). Nothing in the n8n UI was redrawn. "
     "The illustrative run and the sample data are drawn graphics and are labelled on screen the whole time they appear.", ""]
for sc in scenes:
    name = sc["scene"]
    L += [f"## {TITLES[name]}", "",
          f"**Time:** {tc(sc['start'])} – {tc(sc['start'] + sc['duration'])}  ·  **Composition:** `compositions/{name}.html`", "",
          "**On screen:**", ""]
    L += [f"- {v}" for v in VISUALS[name]]
    L += ["", "**Narration:**", ""]
    L += [f"> {s['caption']}" for s in by_scene.get(name, [])]
    L.append("")
(FINAL / "storyboard.md").write_text("\n".join(L))

# ---- editing timeline
tl = {
    "fps": 30, "width": 1920, "height": 1080, "duration": round(total, 3),
    "voice": {"file": "voiceover.wav", "starts_at": LEAD, "duration": timing["voice_duration"]},
    "scenes": [{"scene": s["scene"], "title": TITLES[s["scene"]], "start": round(s["start"], 3),
                "end": round(s["start"] + s["duration"], 3), "composition": f"compositions/{s['scene']}.html"}
               for s in scenes],
    "sentences": [{"scene": s["scene"], "start": round(s["start"] + LEAD, 3), "end": round(s["end"] + LEAD, 3),
                   "text": s["caption"]} for s in timing["sentences"]],
    "source_footage": {
        "file": "raw-footage/n8n-workflow-original.mp4 (read only, unmodified)",
        "privacy_crop": "crop=1554:874:290:132, scale=1920:1080 (lanczos)",
        "clips": {"hook_pan": "25.0-28.5 s", "overview_4x": "live canvas spans, 4x",
                  "zoom_in": "31.9-38.0 s", "pan_email": "49.45-58.25 s", "pan_drafts": "83.52-97.52 s at 1.5x"},
        "stills": "S01-S14 at 6.0, 17.0, 23.0, 29.0, 35.0, 45.0, 54.0, 60.0, 65.5, 71.0, 81.0, 85.0, 91.0, 100.0 s",
    },
    "project_files": "HyperFrames project: index.html + compositions/*.html, generated by build/build.py from build/scenes/*.html",
}
(FINAL / "editing-timeline.json").write_text(json.dumps(tl, indent=2))
print("wrote narration-script.md, storyboard.md, editing-timeline.json; total", tc(total))
