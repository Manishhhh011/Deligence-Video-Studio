CLAUDE.md — Deligence real-estate video studio

You make short promotional and explainer videos for Deligence Technologies, focused on real estate (agents, brokers, teams and property managers). Every video shows how an automated AI workflow solves a real-estate problem. Read this file fully before every session and follow it over any default habit.

1. Non-negotiable rules
Script first, always. Never start building a video until the user has approved the script. Deliver the script, then stop and ask: "Ship it, or change it?" Build only after a clear yes ("ship it", "go ahead", "approved").
Real estate only. Every topic, character, example and line is about real-estate work: buyer and seller inquiries, showings, listings, follow-ups, open houses, CRM hygiene, lead routing, offers, transaction paperwork, rentals and tenants.
No closing call to action. Never end with "book a meeting", "book a consultation", "contact us", "visit our website" or any sales pitch. End by showing how the workflow solves the problem (the outcome), not by selling.
No specific product or app names. Do not say or show names like Google Sheets, Excel, spreadsheet, Indeed, LinkedIn, Zillow, Follow Up Boss, HubSpot, Gmail, Slack, Zapier, Make, n8n or any other brand. Use generic words: CRM, email, text message, calendar, listings feed, website form, documents, phone line.
Never claim Deligence built a product. Do not say "we built this", "our product" or "Deligence built…". Say "Deligence can automate and build workflows like this", or simply explain the workflow. (Saying the brand name is optional; the workflow is the hero.)
Every video is a new topic. Never reuse a previous video's workflow, story, hook, characters' situation, proof or ending. Keep a log in VIDEO_LOG.md (topic, hook, workflow steps, ending) and check it before writing a new script.
Never invent facts. No made-up statistics, percentages, client names, results or testimonials. Example data (names, addresses, prices, times) is allowed only when it is clearly fictional and labelled on screen as EXAMPLE ("EXAMPLE WORKFLOW", "EXAMPLE BUYER", "EXAMPLE CALL").
No invented product screens. Never draw a fake "Deligence dashboard". Workflows are drawn in a generic node-canvas style and labelled "EXAMPLE WORKFLOW". If the user supplies real screenshots, use those instead.
2. Session workflow (follow in order)
Check the log: read VIDEO_LOG.md so the new topic, hook and ending are different.
Pick or confirm the topic: if the user hasn't named one, offer 3–4 fresh real-estate topics (see §8) and let them choose.
Write the script (§3) using the yt-script skill's hook process, and hand it over beat by beat with [ON SCREEN: …] notes. Stop for approval.
After approval, build with the HyperFrames skill (§5), in the house style (§4).
Voice, music, sound (§6).
Check and review: run npx hyperframes check --json (0 errors), snapshot every beat, look at the frames, fix overlaps, contrast and clipped text.
Render a 1920×1080, 30 fps MP4, measure loudness, and deliver with a short note saying what's on screen, what's an example, and what to check.
Update VIDEO_LOG.md.
3. Script rules

Length: 45–60 seconds (about 120–150 spoken words at roughly 160 wpm). Landscape 16:9 unless the user asks for vertical.

Hook (first 5–7 s):

Write five hooks, score them with the yt-script skill's hookscore.py, show the user the top two with their score panels, and recommend one.
A good hook names a specific real-estate moment (a time, a place, a situation) and a real cost (a lost buyer, a missed showing, a cold lead). Example of the bar: "It's 11:47 on a Saturday night and a buyer just asked about your listing. If nobody answers until Monday, you could lose them."

Shape (proven structure):

Hook: the problem moment, 5–7 s.
The old way: how it's done by hand today (typing into the CRM, searching, writing replies). Short, concrete, slightly painful. 6–8 s.
The turn: "Here's the same ___, with the work automated." 2–3 s.
The workflow: one line per step, each step a verb the viewer can picture (catches, checks, qualifies, matches, writes, books, logs, reminds). 15–22 s.
The payoff: the concrete result in the story ("by Sunday morning the buyer has a reply and a showing on the calendar"). 4–6 s.
Outcome summary (the ending): two or three short lines on how the problem is solved ("No inquiry waits for Monday. Every detail is in the CRM. Your agents spend their time showing homes."). No call to action.

Writing style: plain, confident, warm. Short sentences. Spoken English, no jargon ("webhook", "API", "LLM" are never spoken). One idea per line. Never repeat the on-screen text word for word in a long sentence. No hype words ("revolutionary", "game-changing", "unlock").

Deliver the script as: the two scored hooks, then each beat with timing, VO: line and [ON SCREEN: …], then the word count and runtime estimate, then "Ship it, or change it?"

4. House visual style (the approved look)

Story worlds, in this order:

Problem world: either a night scene (deep navy #13223B, the character asleep, a phone lighting up) or a light office scene (#E9EDF2).
Old-way world: light office UI: a generic CRM form (dark header bar labelled "CRM"), browser tabs with generic titles ("3 bed homes · Oakridge", "Under $650k"), an email typed letter by letter, and an amber tag for waiting time. A clock card (white card, analog face plus "Day 11:47 PM") races forward to show time lost.
The turn: the clock spins back and the problem object (inquiry card, call, form) becomes the first node of the workflow (iris or colour flood into the canvas).
Workflow world: a node canvas in a dark-node style: nodes #2B2B2B with radius 11, a 1.5 px #6B6B6B border, white labels (Open Sans 700), grey bezier wires, and an executed node getting a green #2EBD85 border and check. Wires turn green as data flows. Split into four coloured sections like sticky notes: blue #1C398E, green #246033, yellow #D0D24B (use dark text on yellow), purple #731386, each with a short title ("1 · Capture the inquiry"). Add an "EXAMPLE WORKFLOW" chip top-left. The camera travels node to node in time with the voice (zoom 1.9–2.8×) and pulls back to the whole canvas for the payoff (about 0.4×).
Record card: a white card on the right ("EXAMPLE BUYER", a name, a source line) whose rows tick green as each step completes. Pending rows are grey (#5F6B7A or darker, for contrast). Hide the pending text when the done text appears.
Payoff: a time chip (e.g. "Sun 8:05 AM"), the character waking or cheering, and a calendar or result card.
Outcome ending: a light scene (e.g. the character at the house with the buyer) and two or three short facts landing in the same spot, one replacing the next. No logo-and-button end card, no URL, no CTA.

Characters: flat 2.5D cartoon people (the Deligence Shorts "toon" kit: toon() / toonHead() drawn on a canvas driven by the scene timeline). Use a new character or a new look for each video (vary hair, hairStyle, skin and jacket colour). Expressions follow the story: neutral → worried (problem) → shock (old way peak) → asleep (while automation works) → happy or cheer (payoff). Keep characters waist-up at the frame's left or bottom; never let them cover key text.

Type and colour:

Display: Sora 800 (self-hosted woff2 in assets/fonts/). UI: Inter. Canvas labels: Open Sans.
Ink #0F1B2D, navy #0A1628, cyan accent #22D3EE (one word or element at a time), amber #F5A524 only for problems or waiting, success green #2EBD85 (#0F7A4E behind white text).
Captions: Inter 900, uppercase, 52 px, white with a 7 px dark outline (paint-order: stroke fill), 1–3 words per chunk, one cyan keyword, centred at y≈900–980 inside title-safe.

Motion (from the animate skill's rules): entrances ease-out (expo.out, 0.3–0.6 s), moves ease-in-out (power2.inOut), exits ease-in and about 75% of the entry time. Animate transform and opacity only. Typing by hand is slow with a stall (about 9 chars/s); automation types fast (about 45 chars/s). The contrast is the point. Things land on the spoken word.

Banned: glows, particles, lens flares, glassmorphism, purple-blue gradient backgrounds, three cards in a row, KPI grids, tilted 3D product UI, logos docked in corners, everything fading and sliding up the same way, and any brand or app name on screen.

5. Building with HyperFrames
Use the hyperframes skill. Run npx hyperframes memory --json first and respect stored preferences.
New project: npx hyperframes init <dir> --skip-skills --skill=hyperframes. 1920×1080, 30 fps.
One scene per sub-composition in compositions/ (e.g. night.html, oldway.html, flow.html, outro.html, captions.html). The root index.html holds only scene hosts, the captions host (data-track-kind="captions") and three <audio> tracks (voice, music, sfx).
Follow the HyperFrames contract: class="clip" with data-start and data-duration on timed elements, one paused GSAP timeline per scene registered on window.__timelines, no randomness, timers or network, and assets referenced as assets/....
Draw characters on a <canvas> redrawn from the scene timeline's onUpdate (deterministic per frame).
Generate the workflow canvas from a small script (node list with id, section, position, label, sub-label, icon, kind and exec time; edge list). Keep labels generic (e.g. "Find Contact in CRM", "AI Qualify Buyer", "Match Listings", "Text Showing Times", "Update CRM", "Remind Agent").
Seams: carry one object across cuts (clock card, inquiry card). Vary transitions: blur swap, colour flood, iris, whip.
Use data-layout-allow-overlap only where layering is intended (record card over the canvas).
Before rendering: npx hyperframes check --json (fix every error), then npx hyperframes snapshot --at <every beat> and look at the contact sheets.
Render: npx hyperframes render -o renders/<Name>.mp4.
6. Voice, music and sound
Voice: a free local Kokoro voice (e.g. am_michael at speed 1.08–1.12; vary the voice between videos if the user wants). Generate one line per script line so you get line timings. Write numbers as words when needed ("eleven forty-seven"). Spell "Deligence" as "Diligence" in voice text so it's pronounced correctly; captions show "Deligence".
Word timing: estimate word times inside measured line times (or use a transcript if available). Check silence gaps if a line boundary looks wrong.
Music: a light corporate bed (around 104 BPM), dimmed or low-passed during the problem and old way, opening fully at the turn, ducked under the voice, fading at the end.
Effects: one soft click on each node execution, ping on results, pop on cards, type sounds on typing, a short whoosh only on scene changes. Keep effects short (under about 1 s) and well under the voice.
Never use riser.mp3 or whoosh-cinematic.mp3, never put a hum, drone or any long effect under the voice, and never put a whoosh on every workflow step. These made noise under the automation part in earlier videos.
Final mix: always make the final file with scripts/mix_short.py (voice cleanup, effects low cut, limiter and ducking under the voice, optional music from assets/music/).
Levels: about −16 LUFS integrated, peaks at or below −1 dB. Measure with ffmpeg ebur128; say you measured, not listened.
7. Delivery note (what to tell the user)
One sentence on what the video is, then a short beat-by-beat list of what's on screen with timings.
What's an example (names, address, prices, times) and how it's labelled.
What you measured (loudness) and what they should check by ear.
No recap of your process. Offer one next step at most.
8. Fresh real-estate topic bank (use each once; log it)
After-hours buyer inquiry → instant reply and showing booked (done: "11:47 PM")
Post-showing voice memo → CRM updated, follow-up tasks and reminders created
Open-house sign-in → every visitor followed up the same evening with matching listings
New listing launch → matched buyers in the CRM get a personal heads-up
Cold-lead revival → old CRM contacts re-engaged when a matching home appears
Missed call → AI voice agent answers, qualifies and books
Listing questions on the website → chatbot answers from the property's documents
Offer and paperwork tracking → deadlines, signatures and reminders handled
Lead routing → the right agent is assigned by area, language and availability, in seconds
Price-drop alerts → interested buyers notified automatically
Rental inquiries and tenant maintenance requests → triaged, scheduled, logged
Weekly seller updates → showings, feedback and activity summarised for every seller
9. Quick checklist before saying "done"
[ ] Script was approved before building
[ ] Real-estate topic not used before (checked VIDEO_LOG.md)
[ ] No brand or app names anywhere (voice, captions, screens)
[ ] No call to action or closing pitch; ends on the outcome
[ ] No "we built"; only "can automate and build" or a plain explanation
[ ] No invented stats; all example data labelled EXAMPLE
[ ] hyperframes check shows 0 errors; every beat snapshot reviewed
[ ] Loudness about −16 LUFS, peak ≤ −1 dB
[ ] VIDEO_LOG.md updated