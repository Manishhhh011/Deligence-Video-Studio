# n8n Demo: Full Voiceover Script

**Project:** `projects/n8n-workflow-demo/` · **Workflow on screen:** "Deligence - AI Lead Generation Engine" (48 nodes)
**Format:** 1920 × 1080, 30 fps · **Voice:** Kokoro, instructional, speed 0.95 · **Estimated runtime:** ≈ 8:00 (≈ 1,180 words at ~150 wpm)
**Status:** DIRECTION APPROVED (2026-12-09): Hook A selected; all 48 nodes are kept. **Narration is not final.** §14 and §15 are pending the supplementary footage (shot list: `projects/n8n-workflow-demo/analysis/supplementary-shot-list.md`). After that footage arrives, every [I] line is re-checked against the real settings and either confirmed or rewritten. No voice and no render until the final script is approved.

**⚠ Unresolved node details (to confirm from the supplementary footage):**
1. **Deligence Lead Search:** is it a Form Trigger? (§6)
2. **Create spreadsheet:** what is it for, and is it intentionally disconnected? (§12) Do not explain it until confirmed.
3. **Second Groq Chat Model:** what is its exact name? The label overlaps on the canvas; it may be "Groq Chat Model1". (§13)

Ground rules applied in this script:
- Every node is named exactly as it appears on the canvas.
- **[V]** = verified on screen (name, type, subtitle, connection). **[I]** = inferred from the node's name or position. Every [I] line is phrased as an inference in the narration ("by its name…", "as the name says…").
- No promotion, no call to book anything, no sales CTA. "Deligence" is spoken only where it is a real on-screen node name.
- Pronunciation (from the lead-engine pipeline): Kokoro receives "Delligence" and "Air-table". The captions keep the real spelling.

---

## Three opening hooks (scored with the yt-script `hookscore.py`)

| | Hook | Formula | Score |
|---|---|---|---|
| **A: SELECTED ✔** | "You are wasting hours on leads you should never contact. This 48-node n8n workflow lets AI decide, but watch what happens when no email exists." | Impossible Claim / Warning | **71, WORKABLE** (address 96, stakes 88, brevity 86, specificity 68, curiosity 58) |
| B | "You can scrape leads from 3 sources. Why do most never get an email? This 48-node n8n workflow fixes that." | The Question | 61, WORKABLE (scored with "in minutes", which I removed because run time is not shown in the recording) |
| C | "You are probably researching every lead by hand. These 48 n8n nodes do it, and the missing-email step is where it gets clever." | Unclassified | 56, WORKABLE |

Ten earlier drafts scored 35–56. They were rejected mainly for weak curiosity and no direct address.

**Why A:** it names the viewer's cost in the first six words (time on bad leads), makes a specific claim (48 nodes), and opens a question that is only answered at ≈ 5:10: the no-email fallback. That fallback is real and fully visible in the recording (Has Website? false and Email Found? false both route into Needs Hunter). The payoff is guaranteed by the footage.

---

## Script

### 1 · HOOK (0:00–0:12)
> You're wasting hours on leads you should never contact. This forty-eight-node n8n workflow lets AI make that call. But watch what happens when a company has no email.

[ON SCREEN: 3 s live pan from the AI section (source 25.0–28.0 s), cut to still S08 with a highlight pulse on **Needs Hunter**. Title card: "AI Lead Generation Engine · n8n".]

### 2 · THE PROBLEM (0:12–0:30)
> Finding companies is the easy part. The slow part is everything after: checking whether you already have them, deciding whether they're a good fit, finding a real email address, and writing a first message. That's research, and it doesn't scale by hand.

[ON SCREEN: still S01, slow push-in. Four text labels appear one by one: "Already have it?" · "Good fit?" · "Email?" · "First message?"]

### 3 · WHAT THIS AUTOMATION DOES (0:30–0:55)
> This workflow automates that whole chain. It collects companies from LinkedIn and Indeed job listings and from a Maps search, all through Apify. It skips companies that are already in Airtable, scores each new lead with a Groq language model, looks for an email on the company's website, falls back to Hunter when there isn't one, and finally has the AI draft an email, which is saved back to Airtable.

[ON SCREEN: live pan sped up 4× (source 5.7–97.6 s, idle holds removed), so the whole canvas passes in ≈ 18 s. Service labels appear as their nodes pass: Apify · Airtable · Groq · Hunter · Airtable.]

### 4 · SCOPE NOTE (0:55–1:08)
> One note before we start. This recording walks through the workflow on the n8n canvas. It shows every node's name, type and connections, but it doesn't open the node settings. So where I describe what a node does beyond that, I'm going by its name and its position, and I'll say so.

[ON SCREEN: still S05 (zoomed view). Small persistent lower-third: "Canvas walkthrough: settings not shown".]

### 5 · WORKFLOW OVERVIEW (1:08–1:35)
> Here's the structure, left to right, in seven stages. One: two triggers and a config step. Two: two scraping branches. Three: merge and remove duplicates. Four: an AI qualification loop. Five: a score update and a filter. Six: email discovery, with a fallback. And seven: an AI drafting loop that ends in Airtable.

[ON SCREEN: overview map (a clarifying diagram only). Seven labelled stage boxes, each showing a **thumbnail cropped from the real still** for that stage. Animated arrows connect them in order.]

---

### 6 · STAGE 1: TRIGGERS AND CONFIG (1:35–2:05)
> The workflow can start in two ways. **Schedule Trigger** runs it on a timer. **Deligence Lead Search** is a second trigger. Its clipboard icon suggests a form, so a run can also be started by hand. Both connect into a Code node called **Config**. As the name says, that's where the run's settings are defined, and because both triggers pass through it, every run starts from the same settings, however it began.

**⚠ CONFIRM #1:** the trigger type of Deligence Lead Search. If it's confirmed as a Form Trigger, the line becomes "is a Form Trigger, so a run can also be started by submitting a form."

[ON SCREEN: S01. Zoom to the trigger pair, highlight each, then an arrow animation from both into Config.]

### 7 · STAGE 2A: JOB-BOARD SCRAPING (2:05–2:45)
> From Config, the workflow splits. The upper path starts with **Job Searches**, another Code node, which feeds two HTTP Request nodes: **LinkedIn Jobs (Apify)** and **Indeed Jobs (Apify)**. Under each one you can see a POST request to api dot apify dot com. Apify runs scrapers in the cloud, so these requests hand the scraping off to it. Each result then passes through its own Code node: **Normalize LinkedIn** and **Normalize Indeed**. Two sources return data in two different shapes, and normalizing them first is what lets them be merged later.

[ON SCREEN: S01 / S02. Zoom to Job Searches → the two HTTP nodes; a callout magnifies the "POST: https://api.apify.com/v2…" subtitle. Arrows run to the two Normalize nodes.]

### 8 · STAGE 2B: THE MAPS POLLING LOOP (2:45–3:35)
> The lower path handles a slower source. **Maps - Start Run** sends a POST to Apify to start a run. A run like that can take a while, so instead of waiting a fixed time and hoping, the workflow polls. **Maps - Wait** pauses. **Maps - Check Status** asks for the run's status. Then a Switch node, **Maps - Run Done?**, routes on the answer. Its outputs are labelled done, running, and Fallback. Running loops back to Maps - Wait, and the cycle repeats. Done goes to **Maps - Get Items**, which, by its name, fetches the results. Fallback, which catches anything that matches no rule, goes straight to **Normalize Maps**, so the branch never just stops. Start, wait, check, loop: it's one of the most reusable patterns in this workflow.

[ON SCREEN: S01 → S02. Highlight on the Switch with its three output labels magnified. Animated dot travels the running loop twice, then exits via done.]

### 9 · STAGE 3: MERGE, CLEAN, REMOVE DUPLICATES (3:35–4:20)
> All three sources meet at **Merge All Leads**, a Merge node in append mode, with LinkedIn on input one, Indeed on input two, and Maps on input three. Append simply stacks the lists into one. **Combine & Clean**, a Code node, tidies that combined list. Next, **Get Existing Companies** searches Airtable. You can see "search: record" under it. **Keep New Leads Only**, another Code node, then, as its name says, keeps only the companies that aren't already there. And **Save New Lead** creates a record in Airtable for each one. Removing duplicates here, before any AI runs, means no AI calls are spent on companies you already have.

[ON SCREEN: S02 → S03 → S05 (the zoomed recording, most readable). Input 1/2/3 labels highlighted. Airtable subtitles magnified.]

### 10 · STAGE 4: AI QUALIFICATION LOOP (4:20–5:10)
> Now the AI step. **Loop Leads** is a Loop Over Items node with two outputs: loop and done. Each lead goes out through loop into **AI Qualify Lead**. This node has two sub-nodes attached underneath. **Groq Chat Model** is the language model it uses. **Structured Output Parser** makes the model answer in a fixed structure instead of free text, so later nodes can read its fields reliably. The result goes to **Lead Pack**, a Code node that, by its name, packages it, and then to **Wait 15 sec**, a fifteen-second pause, before returning to Loop Leads for the next lead. Pausing between AI calls is a simple way to stay within an API's rate limits. The prompt itself isn't shown in this recording.

[ON SCREEN: S05 / S06 (zoomed). Highlights on Loop Leads' loop/done labels. Dashed sub-node links pulse. A dot travels the cycle Loop Leads → AI Qualify Lead → Lead Pack → Wait 15 sec → Loop Leads.]

### 11 · STAGE 5: SCORE UPDATE AND FILTER (5:10–5:40)
> When every lead has been processed, Loop Leads sends the results out through done, to **Qualified Results**. This looks like a No Operation node, a simple pass-through, and it splits into two branches. One goes to **Update Lead Score**, an Airtable update, named for writing the score back to each record. The other goes to **Qualified Only**, a Filter node. Its condition isn't visible, but the name makes the intent clear: only qualified leads move on.

[ON SCREEN: S07. Branch arrows animate up to Update Lead Score and down to Qualified Only. The "Kept" output label is magnified.]

### 12 · STAGE 6: FINDING AN EMAIL, WITH A FALLBACK (5:40–7:05) · *payoff of the hook*
> Here's the part from the start: what happens when there's no email. **Has Website?** is an If node. If it's true, **Fetch Homepage**, an HTTP Request, loads the company's homepage, and **Extract Website Email**, a Code node, looks for an address in it. Then a second If node, **Email Found?**, checks the result. True goes straight to **Lead With Email**. But false doesn't drop the lead. It goes to **Needs Hunter**, a Merge node, and Needs Hunter has a second input: the leads where Has Website? was false. So every lead without an email, whether it had no website or no address on it, ends up in one place.
>
> From there, **Hunter Domain Search**, an HTTP Request named for the Hunter email-finding service, searches by the company's domain. **Pick Hunter Contact**, a Code node, picks a contact from the results. And **Hunter Found Email?**, a Filter, keeps only the leads that came back with an address. Those join the website emails in Lead With Email, a Merge node where both paths come back together.
>
> One more node branches off Extract Website Email: **Create spreadsheet**, a Google Sheets node. In this recording it shows a warning icon, and nothing connects after it. So it's not part of the main path, and its purpose isn't shown here.

**⚠ CONFIRM #2:** what Create spreadsheet is for. Until you confirm it, the narration states only what the canvas shows (warning icon, no outgoing connection) and gives no purpose.

[ON SCREEN: S07 → S08 → S09 → S10. Two-colour path animation: the "website" path in one colour, the "no email" path in another, both converging on Needs Hunter, then Hunter → Lead With Email. Close-up on the Create spreadsheet warning triangle, labelled "Warning shown in recording".]

### 13 · STAGE 7: AI-DRAFTED EMAILS, SAVED TO AIRTABLE (7:05–7:55)
> The last stage writes the emails. **Email Quality**, a Code node, assesses each address, and **Not Bad**, a Filter, lets through only the ones that are good enough. Then comes a second loop: **Loop Drafts**. Each lead goes to **AI Draft Email**, built the same way as the qualifying step: a **Groq Chat Model** for the language model and **Structured Output Parser1** for a fixed output structure. **Draft Pack** packages the draft, **Wait** pauses, and the loop moves to the next lead. When the loop is done, **Drafts Ready** passes everything to **Save Draft**, an Airtable "update: record". That's the final node in the workflow: by its name, it saves each draft back to the lead's record.

**⚠ CONFIRM #3:** the exact name of the second Groq Chat Model node. The narration currently says "a Groq Chat Model", which is correct whichever name it has. The caption will use the confirmed exact name.

[ON SCREEN: S11 → S12 → S13 → S14. Loop cycle animation as in stage 4. Final hold on Save Draft with highlight.]

### 14 · EXECUTION DEMONSTRATION: ⏸ PENDING SUPPLEMENTARY FOOTAGE
No narration is written yet. It will be written only from the supplementary recording (shot list part C). **Placeholder structure, not content:**
- 14.1 How the run is started (which trigger was used in the recording)
- 14.2 The Maps polling loop as it actually ran (how many running → Wait cycles are visible)
- 14.3 Item counts as they flow through the merge, deduplication and filters (only the numbers shown on screen)
- 14.4 One real AI Qualify Lead input → output example
- 14.5 Which email path the shown leads actually took (website / Hunter / dropped)
- 14.6 One real AI Draft Email output example

Rule: no counts, timings, scores or text will be stated unless they are readable in the new footage.

### 15 · FINAL OUTPUT (AIRTABLE RESULTS): ⏸ PENDING SUPPLEMENTARY FOOTAGE
No narration is written yet. It will be written only from shot list part D. **Placeholder structure:**
- 15.1 The record created by Save New Lead
- 15.2 The field written by Update Lead Score
- 15.3 The draft written by Save Draft
- 15.4 Create spreadsheet output: **only if** you confirm its purpose and it produces something (⚠ CONFIRM #2)

Personal data (names, emails, phone numbers) in the results will be blurred unless it is test data you confirm is safe to show.

### 16 · EDUCATIONAL CONCLUSION (≈ 7:55–8:35 before the pending sections are added)
> So, from trigger to draft: three sources collected through Apify, normalized and merged, checked against Airtable before any AI runs, qualified one lead at a time in a paced loop, given an email from the website or from Hunter, and finished with an AI-drafted email saved back to Airtable. If you're building something similar, these are the patterns worth taking away. Poll long-running jobs instead of waiting blindly. Remove duplicates before you spend on AI. Use structured output so your Code nodes can trust the fields. Pace your loops to respect rate limits. And when you add a fallback branch, merge it back into one path.

[ON SCREEN: overview map again. Each of the five patterns lights up its real stage thumbnail as it is named. End on still S14 with the workflow title. **No CTA, no end-screen pitch.**]

---

**Runtime:** ≈ 8:35 without §14–15. Expected ≈ 10–12 min once they are added; the final figure depends on the supplementary footage. No important step will be shortened to hit a duration.
**Narration status:** §1–13 and §16 are approved in direction only. They get a final accuracy pass after the supplementary footage: inferred lines are confirmed or rewritten, and node settings are added where the new footage shows them.
**Hook payoff check:** the hook promises "what happens when a company has no email", and §12 opens with "Here's the part from the start" and delivers it. ✔
