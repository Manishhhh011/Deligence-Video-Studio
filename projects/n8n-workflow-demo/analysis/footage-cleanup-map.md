# Footage Cleanup Map: `raw-footage/n8n-workflow-original.mp4`

All timestamps are measured, not estimated. Hard cuts come from ffmpeg scene detection (threshold 0.15) and static spans from `freezedetect` (noise 0.001, ≥1.5 s). Source is 60 fps, so each frame is 16.7 ms.

- **The workflow demonstration starts at 5.683 s**, the first frame of the n8n canvas after OBS.
- **The useful demonstration ends at 106.583 s**, the last n8n frame. OBS returns at 106.600 s.
- **Usable footage:** 100.9 s. After removing redundant static holds, **≈ 84 s** of live motion remains.

Static spans are not deleted from the project. Single frames from them become the **held stills** that most of the explanation sits on, because they are the sharpest and most stable frames in the recording.

## Map

| Original timestamp | Action shown | Decision | Reason |
|---|---|---|---|
| 0.000–5.666 | OBS Studio window: recording starts, cursor moves to the taskbar, Chrome preview thumbnails | **Remove** | Not part of the workflow. Shows recording software. |
| 5.683–8.700 | n8n canvas appears; left section settles (triggers, Config, job and Maps branches) | **Keep** | First view of the workflow start; source of still S01 (6.0 s) |
| 8.700–13.600 | Near-static view of the same left section | **Trim to ~1.5 s** live; rest used as stills | Idle; content already in S01 |
| 13.600–18.833 | Pan right: Merge All Leads, Combine & Clean, Get Existing Companies appear | **Keep** | Transition from scraping to merge stage |
| 18.833–20.767 | Static (freeze 1.93 s) | **Remove from live track**; still S02 (17.0 s) covers it | Idle hold |
| 20.767–31.867 | Pan through Keep New Leads Only, Save New Lead, Loop Leads, AI Qualify Lead, Groq Chat Model, Structured Output Parser, Qualified Results | **Keep** | Required stage transitions; stills S03 (23.0 s) and S04 (29.0 s) |
| 31.867–38.000 | Zoom-in on Combine & Clean → Lead Pack / Wait 15 sec | **Keep** | Most readable labels in the recording; still S05 (35.0 s) |
| 38.000–42.233 | Cursor hovers Save New Lead (node toolbar appears) | **Keep ~2 s** | Shows Airtable "create: record" clearly |
| 42.233–49.450 | **Static for 7.2 s** (hover on Groq Chat Model, Loop Leads) | **Remove from live track**; still S06 (45.0 s) | Longest idle section |
| 49.450–56.800 | Pan up and right: Qualified Results, Update Lead Score, Qualified Only, Has Website?, Fetch Homepage, Extract Website Email | **Keep** | Branch point of the workflow; still S07 (54.0 s) |
| 56.800–58.333 | Pan continues to Email Found?, Needs Hunter, Create spreadsheet | **Keep** | Required |
| 58.333–62.000 | Static (3.7 s) | **Remove from live track**; still S08 (60.0 s) | Idle hold |
| 62.000–64.567 | Pan; hover Create spreadsheet | **Keep** | Shows the warning icon on Create spreadsheet |
| 64.567–66.667 | Static (2.1 s) | **Remove from live track**; still S09 (65.5 s) | Idle hold |
| 66.667–79.167 | Pan through Hunter Domain Search, Pick Hunter Contact, Hunter Found Email?, Lead With Email | **Keep** | Hunter fallback path; still S10 (71.0 s) |
| 79.167–83.517 | Static (4.35 s) on Email Quality | **Remove from live track**; still S11 (81.0 s) | Idle hold |
| 83.517–97.600 | Pan to Not Bad, Loop Drafts, AI Draft Email, Groq Chat Model, Structured Output Parser1, Draft Pack, Wait, Drafts Ready, Save Draft | **Keep** | Drafting stage and final output node; stills S12 (85.0 s), S13 (91.0 s) |
| 97.600–103.900 | **Static for 6.3 s** on the final section | **Remove from live track**; still S14 (100.0 s) | Idle hold; best full view of the final stage |
| 103.900–106.583 | Small scroll; sticky notes cut off at the top; hover on Save Draft | **Remove** | Shows nothing new; the partial sticky notes would raise questions the footage cannot answer |
| 106.600–108.000 | OBS Studio window: stopping the recording | **Remove** | Not relevant |

## Crop (applies to all kept footage)

The full frame shows browser tabs, the URL bar, the Windows taskbar, the clock and the account name. None of it explains the workflow, and the account name is personal information.

- **Recommended crop:** x = 290, y = 132, w = 1554, h = 874 (16:9). Scaled to 1920 × 1080, that is ×1.235. Tested on a frame at 54 s: node labels are clearly readable.
- **Keeps:** the n8n workflow title bar ("Deligence - AI Lead Generation Engine", Editor / Executions / Evaluations tabs) and the whole canvas.
- **Removes:** the n8n left sidebar, browser chrome, the right zoom toolbar, the taskbar and the account name.
- The grey canvas minimap that appears bottom-left during pans remains inside the crop. It is real UI, so no masking is planned unless you prefer it.

## Nothing important is removed

Every one of the 48 nodes is visible in at least one kept live segment **and** in at least one held still (see the storyboard's visual-reference column). No node configuration or execution footage exists to preserve; see the analysis, section 2.
