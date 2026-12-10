# Supplementary Footage: Shot List

Purpose: capture what the original recording does not show (node configurations, a real execution, data outputs, the final Airtable results) so the narration can explain them from evidence. The original recording is still used for the workflow overview and the canvas walkthrough. **Do not re-record the canvas tour.**

---

## Part A: Recording setup (once)

| # | Setting | Why |
|---|---|---|
| A1 | Record at **1920 × 1080**, 30 or 60 fps, a single screen with the browser maximised | Matches the original footage |
| A2 | Browser zoom **110–125%** on the n8n tab | Panel text must be readable after the crop |
| A3 | Hide the bookmarks bar and close unrelated tabs if possible | Less to crop and no personal info. I'll crop anyway. |
| A4 | Use the node panel's **Table** view for outputs, and **JSON** only where Table cannot show nested fields | Table is the most readable on video |
| A5 | When a panel opens, **keep the mouse still for about 3 seconds**. Scroll slowly, one screen at a time. | Gives clean frames to hold and zoom |
| A6 | Never open **Credentials** panels, and never show API keys, tokens or the Airtable base ID or URL | Security |
| A7 | Prefer **test data**. If real leads appear, tell me and I'll blur names, emails and phones. | Privacy |
| A8 | Save each part as its own file: `raw-footage/supp-B-configs.mp4`, `supp-C-execution.mp4`, `supp-D-airtable.mp4`, `supp-E-confirm.mp4` | Easy to map. I only read `raw-footage/`. |
| A9 | Narration is not needed; silence is fine. If you speak, I'll use it only for timing notes. | The final voice is Kokoro |

---

## Part B: Node configurations (open each node; parameters tab)

Open each node by double-clicking it. Show the **Parameters** tab top to bottom, then the **Settings** tab only where noted. Shots marked ★ are essential; the rest are desirable. Where a node is simple, about 3 seconds is enough.

### Stage 1: Triggers and config
| Shot | Node | Show | Why |
|---|---|---|---|
| B1 ★ | **Schedule Trigger** | Trigger interval / rule | Say how often it runs |
| B2 ★ | **Deligence Lead Search** | The node's type name (header of the panel) and all form fields | **⚠ CONFIRM #1** trigger type |
| B3 ★ | **Config** | The full code or fields: search terms, locations, limits | Replace "settings are defined" with real settings |

### Stage 2A: Job-board scraping
| Shot | Node | Show | Why |
|---|---|---|---|
| B4 ★ | **Job Searches** | Full code | What job searches it builds |
| B5 ★ | **LinkedIn Jobs (Apify)** | Method, URL (which Apify actor), body. **Hide any token** in the URL or headers. | Which actor runs |
| B6 | **Indeed Jobs (Apify)** | Same as B5, plus the **Settings** tab | What the small icons above the node mean |
| B7 ★ | **Normalize LinkedIn** | Full code | Which fields the common lead shape has |
| B8 | **Normalize Indeed** | Full code (scroll) | Same |

### Stage 2B: Maps polling loop
| Shot | Node | Show | Why |
|---|---|---|---|
| B9 ★ | **Maps - Start Run** | Method, URL (actor), body (search query, location) | What the Maps search is |
| B10 ★ | **Maps - Wait** | Wait amount | Polling interval |
| B11 | **Maps - Check Status** | Method, URL | Status endpoint |
| B12 ★ | **Maps - Run Done?** | **All Switch rules**, the output names, and the Fallback option | Explain the done / running / Fallback conditions accurately |
| B13 | **Maps - Get Items** | Method, URL | Dataset fetch |
| B14 | **Normalize Maps** | Full code | Maps field mapping, and how it treats Fallback items |

### Stage 3: Merge, clean, deduplicate
| Shot | Node | Show | Why |
|---|---|---|---|
| B15 | **Merge All Leads** | Mode and options | Confirm append and any options |
| B16 ★ | **Combine & Clean** | Full code | What "clean" means (dedupe key? field fixes?) |
| B17 ★ | **Get Existing Companies** | Operation, table name, search formula / filter, plus the **Settings** tab | Which fields are compared; what the "loop 1" badge means |
| B18 ★ | **Keep New Leads Only** | Full code | The matching rule for "already exists" |
| B19 ★ | **Save New Lead** | Operation, table, field mapping | Which fields a new lead gets |

### Stage 4: AI qualification loop
| Shot | Node | Show | Why |
|---|---|---|---|
| B20 | **Loop Leads** | Batch size | How many leads per iteration |
| B21 ★ | **AI Qualify Lead** | Panel header (node type), the **full prompt**, the "Require specific output format" option | Exact AI task |
| B22 ★ | **Groq Chat Model** | Model name and options (temperature etc.) | Name the model accurately |
| B23 ★ | **Structured Output Parser** | Full schema or example JSON | Which fields the AI returns (score? qualified? reason?) |
| B24 | **Lead Pack** | Full code | What gets packaged |
| B25 | **Wait 15 sec** | Wait amount | Confirm 15 s |

### Stage 5: Score update and filter
| Shot | Node | Show | Why |
|---|---|---|---|
| B26 | **Qualified Results** | Panel header (node type) | Confirm it is a No Operation node |
| B27 ★ | **Update Lead Score** | Operation, table, record ID field, updated fields | What is written back |
| B28 ★ | **Qualified Only** | Filter conditions | The real qualification rule |

### Stage 6: Email discovery
| Shot | Node | Show | Why |
|---|---|---|---|
| B29 ★ | **Has Website?** | Condition | Exact website check |
| B30 | **Fetch Homepage** | Method, URL expression, Settings tab (timeout, continue on fail?) | How failures are handled |
| B31 ★ | **Extract Website Email** | Full code | How emails are found |
| B32 ★ | **Email Found?** | Condition | Exact check |
| B33 ★ | **Create spreadsheet** | Panel header, parameters, **the warning message** (hover the triangle) | **⚠ CONFIRM #2** purpose and warning |
| B34 | **Needs Hunter** | Mode | Confirm append |
| B35 ★ | **Hunter Domain Search** | Method, URL (Hunter endpoint), query parameters. **Hide the api_key.** | Which Hunter API call |
| B36 ★ | **Pick Hunter Contact** | Full code | How a contact is chosen |
| B37 ★ | **Hunter Found Email?** | Filter conditions | Exact rule |
| B38 | **Lead With Email** | Mode | Confirm append |

### Stage 7: AI drafting loop
| Shot | Node | Show | Why |
|---|---|---|---|
| B39 ★ | **Email Quality** | Full code | What "quality" means |
| B40 ★ | **Not Bad** | Filter conditions | The real threshold |
| B41 | **Loop Drafts** | Batch size | |
| B42 ★ | **AI Draft Email** | Panel header, the **full prompt** | What the AI writes |
| B43 ★ | **Groq Chat Model (second one)** | **Panel title (exact name)**, model, options | **⚠ CONFIRM #3** exact name |
| B44 ★ | **Structured Output Parser1** | Schema | Draft fields (subject? body?) |
| B45 | **Draft Pack** | Full code | |
| B46 | **Wait** | Wait amount | |
| B47 | **Drafts Ready** | Panel header | Confirm No Operation |
| B48 ★ | **Save Draft** | Operation, table, record ID, fields written | What the final node writes |

### Canvas extras
| Shot | Show | Why |
|---|---|---|
| B49 | Scroll up and zoom to read **every sticky note** fully | They were cut off in the original (one fragment reads "…AI failed → Draft Failed"). If they describe error handling, the narration can mention it accurately. |
| B50 | Workflow **Settings** (⋯ menu → Settings): execution order, error workflow | Needed to describe the run order across parallel branches |

---

## Part C: Execution (the run itself)

**Recommended method:** run the workflow once with a **small limit** (for example, reduce the search size in Config), let it finish, then record from the **Executions** tab. A completed execution shows real item counts and every node's input and output without waiting on camera.

| Shot | Show | Required evidence |
|---|---|---|
| C1 ★ | Start the run (click **Execute** or submit the Deligence Lead Search form). Record 5–10 s of nodes turning green. | How a run starts |
| C2 ★ | **Executions** tab → open the completed run → the full canvas with item counts on the connections. Pan slowly left to right. | The whole run at a glance |
| C3 ★ | **Maps - Run Done?** output: at least one item on **running** (if the loop cycled) and the item on **done** | That the polling loop really loops. If Fallback fired, show it; don't force it. |
| C4 ★ | Item counts at **Merge All Leads** (3 inputs), **Combine & Clean**, **Get Existing Companies**, **Keep New Leads Only** | How many leads deduplication removed |
| C5 ★ | **AI Qualify Lead**: input of one lead, then output (Table or JSON) | One real AI qualification example |
| C6 ★ | **Qualified Only**: kept count vs discarded count (if shown) | How many passed |
| C7 ★ | **Has Website?**: items on true and on false | Both branches with real counts |
| C8 ★ | **Extract Website Email** → **Email Found?**: items on true and false | Website email success vs fallback |
| C9 ★ | **Hunter Domain Search** → **Pick Hunter Contact** → **Hunter Found Email?**: output of one item | Real Hunter fallback result (blur the person's details if real) |
| C10 ★ | **Lead With Email**: combined count | Both paths reunited |
| C11 | **Email Quality** output for one item, and **Not Bad** kept count | What "quality" produced |
| C12 ★ | **AI Draft Email**: output for one item (the draft text) | One real draft |
| C13 | **Create spreadsheet**: did it run, error or get skipped in this execution? | ⚠ CONFIRM #2 |
| C14 | If any node failed or was skipped, open it and show the error | Only if it happens; this is not staged |

If some branch has **zero items** in your run (for example, every lead had a website), show that honestly. The narration will say the branch didn't fire in this run rather than invent an example.

---

## Part D: Final Airtable results

| Shot | Show | Why |
|---|---|---|
| D1 ★ | The Airtable table the leads are saved to, with column headers visible (do not show the base URL) | The final output |
| D2 ★ | One **new lead record** created in this run (by Save New Lead) | Proves the create step |
| D3 ★ | The same record's **score** field (by Update Lead Score) | Proves the write-back |
| D4 ★ | The same or another record's **draft** fields (by Save Draft), expanded so the text is readable | The final result of the whole workflow |
| D5 | If Create spreadsheet produced a Google Sheet, show it (only if you confirm its purpose) | ⚠ CONFIRM #2 |

---

## Part E: Confirmations (on screen or just tell me in text)

| # | Question | Fastest evidence |
|---|---|---|
| ⚠1 | Is **Deligence Lead Search** a Form Trigger? | Shot B2 panel header |
| ⚠2 | What is **Create spreadsheet** for, and is it meant to be disconnected or unfinished? | Shot B33 + C13, or a one-line text answer |
| ⚠3 | What is the exact name of the **second Groq Chat Model**? | Shot B43 panel title |

---

**Minimum viable set** if time is short: every ★ shot in parts B, C and D, plus the three confirmations. Expect roughly 6–10 minutes of raw recording. I'll cut it down the same way as the original (a cleanup map with exact timestamps).
