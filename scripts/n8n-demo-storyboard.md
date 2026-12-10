# n8n Demo: Storyboard

Companion to `scripts/n8n-demo-script.md`. All visuals come from `raw-footage/n8n-workflow-original.mp4`, cropped (x 290, y 132, 1554×874 → 1920×1080).
**S01–S14** are held stills at `projects/n8n-workflow-demo/analysis/stills/`. **"Live a–b"** means a real-time or speed-ramped segment of the source between a and b seconds.
Times in the "Video" column are estimates; final times are set from the generated voice and Whisper word timings.

## Part 1: Scene timeline

| # | Video | Script § | Visual (real footage) | Overlay / motion | Caption style | Transition in |
|---|---|---|---|---|---|---|
| 1 | 0:00–0:03 | Hook | Live 25.0–28.0 (pan across AI section) | Title "AI Lead Generation Engine · n8n" fades in | Word-synced, 2 lines max | Cold open |
| 2 | 0:03–0:12 | Hook | S08 | Slow push to **Needs Hunter**; highlight box pulses once | ″ | Hard cut |
| 3 | 0:12–0:30 | Problem | S01 | Slow 1.0→1.08 push; 4 text chips appear in sync with the VO | ″ | 8-frame cross-dissolve |
| 4 | 0:30–0:55 | What it does | Live 5.7–97.6 at 4× speed, idle holds removed | Service tags (Apify, Airtable, Groq, Hunter) pinned near their nodes as they pass | ″ | Cut |
| 5 | 0:55–1:08 | Scope note | S05 | Lower-third "Canvas walkthrough: settings not shown" | ″ | Dissolve |
| 6 | 1:08–1:35 | Overview | Overview map built from 7 real thumbnails cropped from S01–S14 | Stage boxes 1–7 build in; arrows draw left to right | ″ | Dissolve |
| 7 | 1:35–2:05 | Stage 1 | S01 | Zoom 1.0→1.6 on the triggers; highlights; arrows into Config | ″ | Zoom-through from map box 1 |
| 8 | 2:05–2:45 | Stage 2A | S01 → S02 | Pan right; callout magnifier on the "POST: https://api.apify.com/v2…" subtitle | ″ | Pan (continuous) |
| 9 | 2:45–3:35 | Stage 2B | S01 (Maps row) → S02 | Switch outputs magnified; dot animates the "running" loop twice, exits via "done"; Fallback path highlighted | ″ | Pan |
| 10 | 3:35–4:20 | Stage 3 | Live 13.6–18.8 → S03 → S05 | Input 1/2/3 labels highlighted; Airtable subtitles magnified | ″ | Live pan as transition |
| 11 | 4:20–5:10 | Stage 4 | Live 31.9–38.0 (the real zoom-in) → S05 / S06 | Loop cycle dot; sub-node dashed links pulse | ″ | The recording's own zoom |
| 12 | 5:10–5:40 | Stage 5 | Live 49.45–54.0 → S07 | Branch arrows split up and down; "Kept" label magnified | ″ | Live pan |
| 13 | 5:40–7:05 | Stage 6 | S07 → S08 → S09 → S10 (live 66.7–71.0 between them) | Two-colour path animation converging on Needs Hunter; warning close-up on Create spreadsheet | ″ | Pan |
| 14 | 7:05–7:55 | Stage 7 | Live 83.5–97.6 (1.5×) → S11 / S12 / S13 / S14 | Loop cycle dot; final highlight on Save Draft | ″ | Live pan |
| 15 | ⏸ pending | Execution (§14) | **Supplementary footage, shot list part C** | To be designed from the real footage | ″ | ″ |
| 16 | ⏸ pending | Final output (§15) | **Supplementary footage, shot list part D** (Airtable) | Blur boxes on any personal data | ″ | ″ |
| 17 | 7:55–8:35 (shifts later) | Conclusion | Overview map → S14 | 5 pattern labels light up the matching stage thumbnails | ″ | Zoom-out to map |

## Part 2: Node-by-node table (all 48 nodes)

Legend: **[V]** verified on canvas · **[I]** inferred from name/position (narrated as such) · ⚠ needs your confirmation.

| Seq | Exact node name | What it does | Input | Output | Voiceover (excerpt) | Visual reference |
|---|---|---|---|---|---|---|
| 1 | Schedule Trigger | [V] Schedule trigger; starts the workflow on a timer (schedule not shown) | — | Config | "Schedule Trigger runs it on a timer." | S01 (≈ x 330, y 460 in source); live 5.7–13.6 |
| 2 | Deligence Lead Search | [V] Trigger · ⚠ type: Form Trigger by icon | — | Config | "Its clipboard icon suggests a form…" | S01; live 5.7–13.6 |
| 3 | Config | [V] Code · [I] defines run settings | Schedule Trigger; Deligence Lead Search | Job Searches; Maps - Start Run | "…a Code node called Config." | S01, S02 |
| 4 | Job Searches | [V] Code · [I] builds job-search inputs | Config | LinkedIn Jobs (Apify); Indeed Jobs (Apify) | "…starts with Job Searches, another Code node…" | S01, S02, S03 |
| 5 | LinkedIn Jobs (Apify) | [V] HTTP Request, POST to api.apify.com/v2 | Job Searches | Normalize LinkedIn | "…POST request to api dot apify dot com." | S02 (subtitle magnified) |
| 6 | Indeed Jobs (Apify) | [V] HTTP Request, POST to api.apify.com/v2 | Job Searches | Normalize Indeed | ″ | S02 |
| 7 | Normalize LinkedIn | [V] Code · [I] maps results to a common shape | LinkedIn Jobs (Apify) | Merge All Leads (Input 1) | "…Normalize LinkedIn and Normalize Indeed." | S02, S03 |
| 8 | Normalize Indeed | [V] Code · [I] same, for Indeed | Indeed Jobs (Apify) | Merge All Leads (Input 2) | ″ | S02, S03 |
| 9 | Maps - Start Run | [V] HTTP Request, POST to api.apify.com/v2 · [I] starts the run | Config | Maps - Wait | "…sends a POST to Apify to start a run." | S01, S02 |
| 10 | Maps - Wait | [V] Wait (duration not shown) | Maps - Start Run; Maps - Run Done? (running) | Maps - Check Status | "Maps - Wait pauses." | S01, S02 |
| 11 | Maps - Check Status | [V] HTTP Request · [I] asks for run status | Maps - Wait | Maps - Run Done? | "…asks for the run's status." | S01, S02 |
| 12 | Maps - Run Done? | [V] Switch, mode: Rules; outputs done / running / Fallback (rules not shown) | Maps - Check Status | done → Maps - Get Items; running → Maps - Wait; Fallback → Normalize Maps | "Its outputs are labelled done, running, and Fallback." | S02 (outputs magnified) |
| 13 | Maps - Get Items | [V] HTTP Request · [I] fetches results | Maps - Run Done? (done) | Normalize Maps | "…which, by its name, fetches the results." | S02, S03 |
| 14 | Normalize Maps | [V] Code · [I] common lead shape | Maps - Get Items; Maps - Run Done? (Fallback) | Merge All Leads (Input 3) | "…goes straight to Normalize Maps…" | S02, S03 |
| 15 | Merge All Leads | [V] Merge, append, 3 inputs | Normalize LinkedIn / Indeed / Maps | Combine & Clean | "…a Merge node in append mode…" | S02, S03, S04 |
| 16 | Combine & Clean | [V] Code · [I] tidies combined list | Merge All Leads | Get Existing Companies | "…tidies that combined list." | S03, S05 |
| 17 | Get Existing Companies | [V] Airtable, search: record · ⚠ badge icons | Combine & Clean | Keep New Leads Only | "…searches Airtable…" | S05 (subtitle magnified) |
| 18 | Keep New Leads Only | [V] Code · [I] removes existing companies | Get Existing Companies | Save New Lead | "…keeps only the companies that aren't already there." | S05, S06 |
| 19 | Save New Lead | [V] Airtable, create: record | Keep New Leads Only | Loop Leads | "…creates a record in Airtable…" | S05; live 38.0–40.0 (hover) |
| 20 | Loop Leads | [V] Loop Over Items, outputs loop / done | Save New Lead; Wait 15 sec | loop → AI Qualify Lead; done → Qualified Results | "…a Loop Over Items node with two outputs…" | S05, S06 |
| 21 | AI Qualify Lead | [V] LLM node with Model* + Output Parser inputs · ⚠ exact type (Basic LLM Chain?) | Loop Leads (loop) | Lead Pack | "Each lead goes out through loop into AI Qualify Lead." | S05, S06 |
| 22 | Groq Chat Model | [V] Groq chat model sub-node (model name not shown) | — | AI Qualify Lead (Model) | "…the language model it uses." | S05, S06 |
| 23 | Structured Output Parser | [V] Structured Output Parser sub-node (schema not shown) | — | AI Qualify Lead (Output Parser) | "…makes the model answer in a fixed structure…" | S05, S06 |
| 24 | Lead Pack | [V] Code · [I] packages AI result | AI Qualify Lead | Wait 15 sec | "…by its name, packages it…" | S05, S06 |
| 25 | Wait 15 sec | [V] Wait (15 s per its name) | Lead Pack | Loop Leads | "…a fifteen-second pause…" | S05, S06 |
| 26 | Qualified Results | [V] pass-through ⚠ (No Operation icon) | Loop Leads (done) | Update Lead Score; Qualified Only | "This looks like a No Operation node…" | S07 |
| 27 | Update Lead Score | [V] Airtable, update: record; end of branch | Qualified Results | — | "…named for writing the score back…" | S07 |
| 28 | Qualified Only | [V] Filter (output "Kept"; condition not shown) | Qualified Results | Has Website? | "…only qualified leads move on." | S07 |
| 29 | Has Website? | [V] If, true / false | Qualified Only | true → Fetch Homepage; false → Needs Hunter (In 2) | "Has Website? is an If node." | S07, S08 |
| 30 | Fetch Homepage | [V] HTTP Request · [I] loads homepage | Has Website? (true) | Extract Website Email | "…loads the company's homepage…" | S07, S08 |
| 31 | Extract Website Email | [V] Code · [I] finds an email in the page | Fetch Homepage | Email Found?; Create spreadsheet | "…looks for an address in it." | S08, S09 |
| 32 | Email Found? | [V] If, true / false | Extract Website Email | true → Lead With Email (In 1); false → Needs Hunter (In 1) | "True goes straight to Lead With Email…" | S08, S09, S10 |
| 33 | Create spreadsheet | [V] Google Sheets, create: spreadsheet; **warning icon**; end of branch · ⚠ purpose | Extract Website Email | — | "…it shows a warning icon, and nothing connects after it." | S09 (close-up); live 62.0–64.5 (hover) |
| 34 | Needs Hunter | [V] Merge, append, 2 inputs | Email Found? (false); Has Website? (false) | Hunter Domain Search | "…every lead without an email… ends up in one place." | S08, S09 |
| 35 | Hunter Domain Search | [V] HTTP Request (named for Hunter; URL not shown) | Needs Hunter | Pick Hunter Contact | "…searches by the company's domain." | S09, S10 |
| 36 | Pick Hunter Contact | [V] Code · [I] picks a contact | Hunter Domain Search | Hunter Found Email? | "…picks a contact from the results." | S09, S10 |
| 37 | Hunter Found Email? | [V] Filter (output "Kept") | Pick Hunter Contact | Lead With Email (In 2) | "…keeps only the leads that came back with an address." | S10, S11 |
| 38 | Lead With Email | [V] Merge, append, 2 inputs | Email Found? (true); Hunter Found Email? | Email Quality | "…where both paths come back together." | S10, S11, S12 |
| 39 | Email Quality | [V] Code · [I] assesses the address | Lead With Email | Not Bad | "…assesses each address…" | S11, S12, S14 |
| 40 | Not Bad | [V] Filter (output "Kept") | Email Quality | Loop Drafts | "…lets through only the ones that are good enough." | S12, S13, S14 |
| 41 | Loop Drafts | [V] Loop Over Items, loop / done | Not Bad; Wait | loop → AI Draft Email; done → Drafts Ready | "…a second loop: Loop Drafts." | S13, S14 |
| 42 | AI Draft Email | [V] LLM node with Model* + Output Parser · ⚠ exact type | Loop Drafts (loop) | Draft Pack | "…built the same way as the qualifying step…" | S14 |
| 43 | Groq Chat Model (2nd) ⚠ exact name (label overlaps; may be "Groq Chat Model1") | [V] Groq chat model sub-node | — | AI Draft Email (Model) | "…a Groq Chat Model for the language model…" | S14 |
| 44 | Structured Output Parser1 | [V] Structured Output Parser sub-node | — | AI Draft Email (Output Parser) | "…Structured Output Parser1…" | S14 |
| 45 | Draft Pack | [V] Code · [I] packages the draft | AI Draft Email | Wait | "Draft Pack packages the draft…" | S14 |
| 46 | Wait | [V] Wait (duration not shown) | Draft Pack | Loop Drafts | "…Wait pauses…" | S14 |
| 47 | Drafts Ready | [V] pass-through ⚠ (No Operation icon) | Loop Drafts (done) | Save Draft | "…Drafts Ready passes everything to Save Draft…" | S14 |
| 48 | Save Draft | [V] Airtable, update: record; final node | Drafts Ready | — | "That's the final node in the workflow…" | S14 (final hold) |

**⚠ Unresolved, awaiting confirmation:** row 2 (Deligence Lead Search trigger type), row 33 (Create spreadsheet purpose; no purpose will be narrated until confirmed), row 43 (exact name of the second Groq Chat Model).

**Status:** the storyboard is not final. Once the supplementary footage arrives, the "Visual reference" column gains the real configuration shot for each node (part B of the shot list), and [I] entries are confirmed or corrected.

**Coverage check:** 48 of 48 nodes appear in the script, in this table, and in at least one held still. The sticky notes are not nodes and are not covered (their content is unreadable).
