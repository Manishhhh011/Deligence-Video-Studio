# Workflow Analysis: "Deligence - AI Lead Generation Engine" (n8n)

Source: `raw-footage/n8n-workflow-original.mp4` (read-only, never modified)
Method: ffprobe, silencedetect, volumedetect, scene detection (thresholds 0.02 and 0.15), freezedetect, 1 fps frame extraction, full-resolution frame review and zoomed crops of ambiguous connections.
Reference stills: `analysis/stills/` (S01 to S14, plus `contact-sheet_every3s.jpg`)

---

## 1. Technical properties of the raw recording

| Property | Value |
|---|---|
| Container / video codec | MP4 / H.264 |
| Resolution | 1920 × 1080 |
| Frame rate | 60 fps (6,480 frames) |
| Duration | 108.000 s |
| Video bitrate | ~892 kb/s |
| Audio | AAC, 48 kHz, stereo, ~192 kb/s |
| Audio level | mean −52.4 dB, peak −16.9 dB |
| Narration | **None.** The audio is near-silent with brief blips (mouse clicks or system sounds). Nothing to transcribe. |
| Recorded | 12/8/2026, 11:32–11:34 AM (from the on-screen clock) |
| n8n instance | Self-hosted, `localhost:5678/workflow/9PIAeMubO48NG4LZ` |

## 2. What the recording actually shows (important)

The recording is a **canvas tour**. Between 5.68 s and 106.60 s the n8n Editor tab is panned from left to right across the whole workflow, with one zoom-in at about 32–38 s and mouse hovering over nodes.

**Not shown anywhere in the recording:**

- No node is opened. **No parameters, prompts, code, conditions, URLs beyond the canvas subtitle, or credentials are visible.**
- The workflow is **not executed**. The Execute button is never clicked, the Logs panel stays collapsed and the Executions tab is never opened.
- **No input or output data** appears for any node (no run counts, no green check marks, no item counts).
- No Airtable base, Google Sheet, Apify run, Hunter result or email draft is shown.

**Consequence:** the canvas confirms every node's **name, type (from its icon), subtitle and connections**. It does **not** confirm what any node is configured to do. Everything below marked *Inferred* comes from the node name and type only and must be confirmed by you or by additional footage before it is narrated as fact.

## 3. Workflow purpose (verified level)

From the workflow title and the visible node names and types, the workflow:

1. Starts from a schedule or a form.
2. Collects candidate companies from three sources through Apify API calls (LinkedIn jobs, Indeed jobs and a Google Maps run).
3. Normalizes, merges and cleans the results.
4. Compares them against existing Airtable records and saves only new leads.
5. Runs each lead through an AI step (Groq model, structured output) and writes a score back to Airtable.
6. For qualified leads, looks for a contact email on the company website and falls back to Hunter when there is no website or no email.
7. Runs a second AI step that drafts an email for each lead with a good-enough email and saves the draft to Airtable.

## 4. Node inventory: 48 nodes

Type legend, identified by the standard n8n icon (confidence in brackets):
Code = `{ }` orange (high) · HTTP Request = globe (high) · Wait = hourglass (high) · Switch = blue fork, subtitle "mode: Rules" (high) · Merge = merge arrow, subtitle "append" (high) · Airtable = Airtable logo, subtitle "search/create/update: record" (high) · Loop Over Items = circular arrow with done/loop outputs (high) · Filter = three-line funnel with "Kept" output (high) · If = green fork with true/false outputs (high) · Google Sheets = Sheets logo (high) · Groq Chat Model = Groq logo (high) · Structured Output Parser (high) · LLM chain = node with "Model*" and "Output Parser" inputs (**medium**: consistent with *Basic LLM Chain*; not confirmed) · No Operation = `>>` icon (**medium**) · Form Trigger = clipboard icon with trigger bolt (**medium**).

### Stage A: Triggers and configuration

| # | Exact node name | Type | Receives from | Sends to | Visible details |
|---|---|---|---|---|---|
| 1 | Schedule Trigger | Schedule Trigger | (trigger) | Config | Trigger bolt. Schedule not visible. |
| 2 | Deligence Lead Search | Form Trigger (medium confidence) | (trigger) | Config | Trigger bolt, clipboard icon. Form fields not visible. |
| 3 | Config | Code | Schedule Trigger, Deligence Lead Search | Job Searches; Maps - Start Run | Both triggers feed it. *Inferred:* sets the search parameters used downstream. |

### Stage B1: Job-board scraping (upper branch)

| # | Exact node name | Type | Receives from | Sends to | Visible details |
|---|---|---|---|---|---|
| 4 | Job Searches | Code | Config | LinkedIn Jobs (Apify); Indeed Jobs (Apify) | *Inferred:* builds the job search inputs. |
| 5 | LinkedIn Jobs (Apify) | HTTP Request | Job Searches | Normalize LinkedIn | Subtitle `POST: https://api.apify.com/v2…` (truncated) |
| 6 | Indeed Jobs (Apify) | HTTP Request | Job Searches | Normalize Indeed | Subtitle `POST: https://api.apify.com/v2…` (truncated); small settings icons above the node |
| 7 | Normalize LinkedIn | Code | LinkedIn Jobs (Apify) | Merge All Leads (Input 1) | *Inferred:* maps LinkedIn results to a common lead shape. |
| 8 | Normalize Indeed | Code | Indeed Jobs (Apify) | Merge All Leads (Input 2) | Same, for Indeed. |

### Stage B2: Google Maps scraping with a polling loop (lower branch)

| # | Exact node name | Type | Receives from | Sends to | Visible details |
|---|---|---|---|---|---|
| 9 | Maps - Start Run | HTTP Request | Config | Maps - Wait | Subtitle `POST: https://api.apify.com/v2…`. *Inferred:* starts an Apify actor run. |
| 10 | Maps - Wait | Wait | Maps - Start Run; Maps - Run Done? (running) | Maps - Check Status | Wait duration not visible. |
| 11 | Maps - Check Status | HTTP Request | Maps - Wait | Maps - Run Done? | No subtitle visible. |
| 12 | Maps - Run Done? | Switch, "mode: Rules" | Maps - Check Status | **done** → Maps - Get Items · **running** → back to Maps - Wait · **Fallback** → Normalize Maps | Output names are visible (verified with a zoomed crop). Rule conditions not visible. |
| 13 | Maps - Get Items | HTTP Request | Maps - Run Done? (done) | Normalize Maps | *Inferred:* fetches the run's dataset. |
| 14 | Normalize Maps | Code | Maps - Get Items; Maps - Run Done? (Fallback) | Merge All Leads (Input 3) | Receives both the result path and the fallback path. |

**Verified pattern:** start, then wait, check, and branch. While the run reports "running", the Switch loops back to the Wait. This is a polling loop for a long-running external job.

### Stage C: Merge, clean, deduplicate, store

| # | Exact node name | Type | Receives from | Sends to | Visible details |
|---|---|---|---|---|---|
| 15 | Merge All Leads | Merge, "append" | Normalize LinkedIn (1), Normalize Indeed (2), Normalize Maps (3) | Combine & Clean | Three inputs, append mode (verified). |
| 16 | Combine & Clean | Code | Merge All Leads | Get Existing Companies | *Inferred:* cleans and deduplicates the combined list. |
| 17 | Get Existing Companies | Airtable, "search: record" | Combine & Clean | Keep New Leads Only | Badge icons above node (a loop icon and "1"). Their meaning is not confirmed. |
| 18 | Keep New Leads Only | Code | Get Existing Companies | Save New Lead | *Inferred:* removes companies already in Airtable. |
| 19 | Save New Lead | Airtable, "create: record" | Keep New Leads Only | Loop Leads | Creates records. Table and fields not visible. |

### Stage D: AI qualification loop

| # | Exact node name | Type | Receives from | Sends to | Visible details |
|---|---|---|---|---|---|
| 20 | Loop Leads | Loop Over Items | Save New Lead; Wait 15 sec (loop-back) | **loop** → AI Qualify Lead · **done** → Qualified Results | Batch size not visible. |
| 21 | AI Qualify Lead | LLM chain (medium: Basic LLM Chain) | Loop Leads (loop) | Lead Pack | Sub-node inputs "Model*" and "Output Parser". Prompt not visible. |
| 22 | Groq Chat Model | Groq Chat Model (sub-node) | n/a | AI Qualify Lead (Model) | Model name not visible. |
| 23 | Structured Output Parser | Structured Output Parser (sub-node) | n/a | AI Qualify Lead (Output Parser) | Schema not visible. |
| 24 | Lead Pack | Code | AI Qualify Lead | Wait 15 sec | *Inferred:* combines the AI result with lead data. |
| 25 | Wait 15 sec | Wait | Lead Pack | back to Loop Leads | Name states 15 seconds. *Inferred:* paces calls to the AI API. |

### Stage E: Score write-back and qualification filter

| # | Exact node name | Type | Receives from | Sends to | Visible details |
|---|---|---|---|---|---|
| 26 | Qualified Results | No Operation (medium) | Loop Leads (done) | Update Lead Score; Qualified Only | Fans out to two branches. |
| 27 | Update Lead Score | Airtable, "update: record" | Qualified Results | (end) | Terminal node. |
| 28 | Qualified Only | Filter | Qualified Results | Has Website? (Kept) | Condition not visible. *Inferred:* keeps leads the AI marked qualified. |

### Stage F: Email discovery (website first, Hunter fallback)

| # | Exact node name | Type | Receives from | Sends to | Visible details |
|---|---|---|---|---|---|
| 29 | Has Website? | If | Qualified Only (Kept) | **true** → Fetch Homepage · **false** → Needs Hunter (Input 2) | Verified branches. |
| 30 | Fetch Homepage | HTTP Request | Has Website? (true) | Extract Website Email | No subtitle visible. |
| 31 | Extract Website Email | Code | Fetch Homepage | Email Found?; **Create spreadsheet** | Has two outgoing connections. |
| 32 | Email Found? | If | Extract Website Email | **true** → Lead With Email (Input 1) · **false** → Needs Hunter (Input 1) | Verified branches. |
| 33 | Create spreadsheet | Google Sheets, "create: spreadsheet" | Extract Website Email | (end) | **Shows a red warning triangle**, meaning n8n reports an issue with the node (often missing credentials or parameters). Purpose unclear. See section 8. |
| 34 | Needs Hunter | Merge, "append" | Email Found? (false) → Input 1; Has Website? (false) → Input 2 | Hunter Domain Search | Collects every lead that still has no email. |
| 35 | Hunter Domain Search | HTTP Request | Needs Hunter | Pick Hunter Contact | An HTTP Request named for Hunter, not the native Hunter node. URL not visible. |
| 36 | Pick Hunter Contact | Code | Hunter Domain Search | Hunter Found Email? | *Inferred:* chooses one contact from the Hunter results. |
| 37 | Hunter Found Email? | Filter | Pick Hunter Contact | Lead With Email (Input 2) (Kept) | Condition not visible. |
| 38 | Lead With Email | Merge, "append" | Email Found? (true) → Input 1; Hunter Found Email? (Kept) → Input 2 | Email Quality | Reunites both email paths. |

### Stage G: AI email drafting loop and save

| # | Exact node name | Type | Receives from | Sends to | Visible details |
|---|---|---|---|---|---|
| 39 | Email Quality | Code | Lead With Email | Not Bad | *Inferred:* grades the email (for example generic or personal). Logic not visible. |
| 40 | Not Bad | Filter | Email Quality | Loop Drafts (Kept) | Condition not visible. |
| 41 | Loop Drafts | Loop Over Items | Not Bad; Wait (loop-back) | **loop** → AI Draft Email · **done** → Drafts Ready | |
| 42 | AI Draft Email | LLM chain (medium) | Loop Drafts (loop) | Draft Pack | Inputs "Model*" and "Output Parser". |
| 43 | Groq Chat Model *(second instance)* | Groq Chat Model (sub-node) | n/a | AI Draft Email (Model) | **Exact name uncertain.** Its label overlaps the next label on canvas ("Groq Chat ModelStructured Output Parser1"). n8n usually names a duplicate "Groq Chat Model1". |
| 44 | Structured Output Parser1 | Structured Output Parser (sub-node) | n/a | AI Draft Email (Output Parser) | |
| 45 | Draft Pack | Code | AI Draft Email | Wait | |
| 46 | Wait | Wait | Draft Pack | back to Loop Drafts | Duration not visible. |
| 47 | Drafts Ready | No Operation (medium) | Loop Drafts (done) | Save Draft | |
| 48 | Save Draft | Airtable, "update: record" | Drafts Ready | (end) | Final node. Updates (not creates) a record, which suggests drafts are written onto the lead record created in step 19. *Inferred.* |

**Also on canvas (not nodes):** coloured sticky notes above the final section, visible only at 104.1–106.6 s and cut off by the top edge. The only legible fragment is "… AI failed → Draft Failed". Their content cannot be read from this recording.

## 5. Execution sequence (by graph topology)

```
Schedule Trigger ─┐
                  ├─► Config ─┬─► Job Searches ─┬─► LinkedIn Jobs (Apify) ─► Normalize LinkedIn ─┐(1)
Deligence Lead ───┘           │                 └─► Indeed Jobs (Apify) ──► Normalize Indeed ───┤(2)
Search                        └─► Maps - Start Run ─► Maps - Wait ◄─────────(running)─┐         │
                                                     └─► Maps - Check Status ─► Maps - Run Done?
                                                         (done) ─► Maps - Get Items ─► Normalize Maps ─┤(3)
                                                         (Fallback) ───────────────► Normalize Maps    │
Merge All Leads ◄────────────────────────────────────────────────────────────────────────────────────┘
 └─► Combine & Clean ─► Get Existing Companies ─► Keep New Leads Only ─► Save New Lead ─► Loop Leads
Loop Leads (loop) ─► AI Qualify Lead [Groq Chat Model + Structured Output Parser] ─► Lead Pack ─► Wait 15 sec ─► Loop Leads
Loop Leads (done) ─► Qualified Results ─┬─► Update Lead Score  (end)
                                        └─► Qualified Only ─► Has Website?
Has Website? (true) ─► Fetch Homepage ─► Extract Website Email ─┬─► Email Found?
                                                                 └─► Create spreadsheet  (end, ⚠ warning)
Email Found? (true) ─────────────────────────────────────────────► Lead With Email (1)
Email Found? (false) ─► Needs Hunter (1)
Has Website? (false) ─► Needs Hunter (2)
Needs Hunter ─► Hunter Domain Search ─► Pick Hunter Contact ─► Hunter Found Email? ─► Lead With Email (2)
Lead With Email ─► Email Quality ─► Not Bad ─► Loop Drafts
Loop Drafts (loop) ─► AI Draft Email [Groq Chat Model + Structured Output Parser1] ─► Draft Pack ─► Wait ─► Loop Drafts
Loop Drafts (done) ─► Drafts Ready ─► Save Draft  (end)
```

Note: this is the order the graph allows, not an observed run. n8n's exact execution order across parallel branches depends on the workflow's execution-order setting, which is not visible.

## 6. Data flow, integrations, input and output

- **Input:** one of two triggers (Schedule Trigger or Deligence Lead Search), then Config. The actual search criteria are not visible.
- **External services (verified by icon or URL):** Apify API (`api.apify.com/v2`, three POST nodes plus two Maps polling or fetch nodes), Airtable (search, create, update ×2), Groq (two chat model sub-nodes), Google Sheets (one node, warning state), Hunter (by node name only; HTTP Request node, URL not visible), and company websites (Fetch Homepage).
- **Data objects (inferred from names):** raw job and Maps results → normalized leads → merged and cleaned list → new leads only (stored in Airtable) → AI-scored leads (score written back) → qualified leads → leads with an email → email-quality-checked leads → AI drafts (saved to Airtable).
- **Final output (verified level):** Airtable record updates by **Save Draft** and **Update Lead Score**, plus new records from **Save New Lead**. What the records contain is not shown.

## 7. Important timestamps in the original recording

| Time (s) | What happens |
|---|---|
| 0.00–5.68 | OBS Studio window (recording just started). Hard cut at **5.683**. |
| 5.68–8.70 | n8n canvas appears; leftmost section is visible (triggers, Config, Maps loop, job branch) |
| 8.70–13.60 | Near-static view of the left section |
| 13.60–20.80 | Slow pan right to Merge All Leads, Combine & Clean, Get Existing Companies (static 18.83–20.77) |
| 20.80–31.90 | Pan through dedupe and Airtable to Loop Leads, AI Qualify Lead and Groq Chat Model |
| 31.90–38.00 | **Zoom-in** on Combine & Clean → Lead Pack / Wait 15 sec (largest labels in the recording) |
| 38.00–49.45 | Hovers on Save New Lead, Groq Chat Model and Loop Leads. **Fully static 42.23–49.45 (7.2 s).** |
| 49.45–56.80 | Pan up and right: Qualified Results, Update Lead Score, Qualified Only, Has Website?, Fetch Homepage |
| 56.80–68.10 | Email Found?, Needs Hunter, Create spreadsheet (hover). Static 58.33–62.00 and 64.57–66.67 |
| 68.10–79.17 | Pan through Hunter Domain Search, Pick Hunter Contact, Hunter Found Email?, Lead With Email |
| 79.17–83.52 | Static on Email Quality |
| 83.52–97.60 | Pan to Not Bad, Loop Drafts, AI Draft Email, Draft Pack, Wait, Drafts Ready, Save Draft |
| 97.60–103.90 | **Fully static** on the final section (6.3 s) |
| 104.12–106.60 | Slight scroll; sticky notes cut off at the top; hover on Save Draft |
| 106.60–108.00 | OBS Studio window (stopping the recording). Hard cut at **106.600**. |

## 8. Unclear or unverified details: please confirm or supply footage

1. **No execution and no configuration footage** (section 2). This is the single biggest gap. The brief asks for an execution demonstration, real outputs and node settings, and **none of these exist in this recording**.
2. **Deligence Lead Search**: exact trigger type (Form Trigger?) and its form fields.
3. **Config / Job Searches**: which search terms, locations or roles they set.
4. **Apify actors**: which actors the three POST calls start (LinkedIn jobs, Indeed jobs, Google Maps scraper are implied by names only).
5. **Maps - Run Done?**: Switch rules, and what the **Fallback** output means in practice.
6. **Merge-node options** beyond "append".
7. **Combine & Clean, Keep New Leads Only, Lead Pack, Pick Hunter Contact, Email Quality, Draft Pack, Extract Website Email**: the code itself.
8. **AI Qualify Lead / AI Draft Email**: node type (Basic LLM Chain?), prompts, the Groq model name and the output schemas.
9. **Filter conditions**: Qualified Only, Hunter Found Email?, Not Bad.
10. **Wait** (drafting loop) and **Maps - Wait** durations.
11. **Create spreadsheet** (Google Sheets): **shows a warning triangle** and has no outgoing connection. Is it an unfinished or test branch? I recommend either explaining it as "an optional export branch that is not configured in this recording" or confirming its purpose. I will not invent one.
12. **Second Groq Chat Model's exact name** (overlapping label).
13. **Badge icons** on some nodes (Get Existing Companies "loop 1", HTTP nodes "loop →", Code nodes "circle"). These look like node-settings indicators, but the recording does not show which settings they are.
14. **Sticky notes**: their content is unreadable.
15. **Branding / privacy**: the workflow name and one node contain "Deligence". These are real names, so they stay on screen, but the narration will not promote them. Browser tabs, the URL, the Windows taskbar and the account name "Manish Baghel" are also visible; the edit plan crops these out.

## 9. Recommended video structure

The footage is only ~101 s of usable canvas panning, but a complete 48-node explanation needs roughly **7–8 minutes**. The video therefore uses **real frames from the recording held as stills**, with controlled pans and zooms, highlight boxes and arrows, as the main visual layer. Real-time pan segments serve as transitions between stages. No n8n UI is recreated or faked.

1. Hook (0:00–0:12)
2. Problem and what this automation does (0:12–0:45)
3. Full-workflow overview, a map of the 7 stages (0:45–1:20)
4. Stage A: triggers and Config
5. Stage B1: job-board scraping
6. Stage B2: Google Maps polling loop
7. Stage C: merge, clean, deduplicate, store
8. Stage D: AI qualification loop
9. Stage E: score write-back and filter
10. Stage F: email discovery with Hunter fallback (including the Create spreadsheet caveat)
11. Stage G: AI drafting loop and save
12. Execution demo and final output: **blocked; needs additional footage** (see section 8, item 1)
13. Educational recap: the reusable patterns (polling loop, dedupe before AI, rate-limit waits, fallback enrichment, merge-to-reunite branches)
