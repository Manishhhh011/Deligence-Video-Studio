# Storyboard: AI Lead Generation Engine (n8n workflow explainer)

1920×1080, 30 fps, 3:48.50. Every n8n image is the real screen recording or a still taken from it, privacy-cropped (browser tabs, URL bar, taskbar and account name removed). Nothing in the n8n UI was redrawn. The illustrative run and the sample data are drawn graphics and are labelled on screen the whole time they appear.

## Hook (Hook A, as approved)

**Time:** 0:00.00 – 0:08.10  ·  **Composition:** `compositions/hook.html`

**On screen:**

- Real footage: privacy-cropped pan across the n8n canvas (raw 25.0-28.5 s), darkened.
- Kinetic type: "Hours lost on / the wrong leads", then "48 nodes. One workflow. / AI decides who's worth it."
- Cut to real still S10; camera pushes in on the real node Needs Hunter (teal box) with the line "No email? Watch this." and the label "Needs Hunter / real node in the workflow".

**Narration:**

> You're wasting hours on leads you should never contact.
> This 48-node n8n workflow lets AI make that call.
> But watch what happens when a company has no email.

## The problem

**Time:** 0:08.10 – 0:23.37  ·  **Composition:** `compositions/problem.html`

**On screen:**

- Plain dark stage, no n8n UI.
- Text: "Finding companies is easy." / "The hard part comes after."
- Card "For every company, done by hand": four rows tick in on the spoken words check, decide, find, write.
- The card shrinks into one tile; on "hundreds" 32 tiles fill the frame. Text: "For a few, fine. For hundreds, a full-time job."

**Narration:**

> Finding companies to contact is rarely the hard part.
> The hard part is everything that comes after.
> For every company, someone has to check if it's already on your list, decide if it's a good fit, find a real email address, and write a first message.
> For a few companies, that's fine. For hundreds, it becomes a full-time job.

## Meet the workflow

**Time:** 0:23.37 – 0:43.20  ·  **Composition:** `compositions/meet.html`

**On screen:**

- Real footage: the screen recording of the whole canvas, sped up, tagged "Real workflow · screen recording, sped up".
- Highlight on the real workflow title in the n8n header, label "The real workflow / as named in n8n".
- Simple box diagram: "Each box does one job, then passes it on"; label "48 nodes in this workflow".
- Stage map built from five crops of the real canvas: "One workflow, five stages".

**Narration:**

> This is the real workflow, called AI Lead Generation Engine, built in n8n.
> In n8n, each box on the canvas does one job and passes its results to the next.
> This workflow links forty-eight of those boxes together.
> Instead of walking through every box, we'll follow it in five stages: find companies, filter and qualify them, find an email, draft a message, and save the results.

## Stage 1: Find companies

**Time:** 0:43.20 – 1:15.93  ·  **Composition:** `compositions/discover.html`

**On screen:**

- Real still S01 with camera moves (every scene also has a slow 4% push-in so no shot sits still). Stage chip "Stage 1 / Find companies".
- Highlights on the two real trigger nodes and the Config node (described only as "a schedule and a second trigger"; the second trigger's type is not claimed).
- Highlights and labels on the LinkedIn and Google Maps branches (the Indeed branch is deliberately not mentioned or highlighted); zoom on the Maps - Start Run node, whose Apify call is visible, with "Apify runs the scrapers in the cloud".
- Card: "A company that's hiring / is often a company that's growing."
- Dot travels the real Google Maps wait/check loop, label "Still running? Wait, then check again".
- Dots travel from the three Normalize nodes into Merge All Leads, label "One merged list".

**Narration:**

> Stage one: finding companies.
> The workflow has two starting points, a schedule and a second trigger, and both feed into one settings step.
> From there, it searches for companies in places like LinkedIn job listings and Google Maps.
> The searches run through Apify, a service that runs web scrapers in the cloud.
> Job listings are a useful signal, because a company that's hiring is often a company that's growing.
> The Maps search takes longer, so the workflow starts it, waits, checks whether it has finished, and keeps checking until it has.
> Each source returns data in its own format, so the results are reshaped into one format and merged into a single list.

## Stage 2: Filter and qualify

**Time:** 1:15.93 – 1:50.73  ·  **Composition:** `compositions/qualify.html`

**On screen:**

- Real still S05: highlights on Combine, Get Existing, Keep New and Save New, with labels "Compared with Airtable / companies already stored", "Already there? Dropped.", "New companies saved". Short real zoom clip first.
- Card: "No AI calls spent on companies you already have".
- Real still S06: AI Qualify Lead with its Groq chat model, Structured Output Parser and Wait 15 sec; labels "Groq language model", "Fixed answer structure", "15-second pause"; a dot loops through the batch loop.
- Camera moves to Update Lead Score ("Score written to Airtable") and Qualified Only ("Only qualified leads continue").

**Narration:**

> Stage two: filtering and qualifying.
> First, the combined list is cleaned up and compared with the companies already stored in Airtable.
> Anything already there is dropped, and only new companies are saved.
> That matters, because the next step uses AI, and there's no point spending AI calls on a company you already have.
> Each new lead then goes, one at a time, to an AI step powered by a Groq language model.
> The AI answers in a fixed structure, so the rest of the workflow can read its answer reliably.
> Between leads, the workflow pauses for fifteen seconds, so it doesn't send requests too fast.
> When every lead is done, a score is written back to Airtable, and only the qualified leads move forward.

## Stage 3: Find an email (with the Hunter fallback)

**Time:** 1:50.73 – 2:21.93  ·  **Composition:** `compositions/email.html`

**On screen:**

- Real footage: short pan over the email section (raw 49.45 s on, 2x).
- Real still S08: coral route drawn along the real connection lines through Has Website?, Fetch, Extract and Email Found?; labels "Website? Load the homepage", "Look for an email on it", "Found: moves on".
- Teal routes for the two misses: "No email on the site" and "No website at all".
- Real still S10: both teal routes enter Needs Hunter, then Hunter Domain Search, Pick Hunter Contact and Hunter Found Email?; coral and teal routes converge on Lead With Email.

**Narration:**

> Stage three: finding an email address. This is the part from the beginning.
> If a company has a website, the workflow loads its homepage and looks for an email address on it.
> If it finds one, that lead moves straight on.
> But what if there's no email on the site? Or no website at all?
> Those leads aren't thrown away. Both cases are collected in one place and sent to a fallback: Hunter, an email-finding service that searches by company domain.
> The workflow picks a contact from Hunter's results and keeps only the leads where an email was found.
> Then the website route and the Hunter route join back together, into one list of leads that have an email.

## Stages 4 and 5: Draft a message, save the results

**Time:** 2:21.93 – 2:45.73  ·  **Composition:** `compositions/draft.html`

**On screen:**

- Real footage: short pan over the drafting section (raw 83.52 s on, sped up).
- Real still S14: highlights on Email Quality, Not Bad, AI Draft Email with its Groq model and output parser, and Wait; a dot loops.
- Chip changes to "Stage 5 / Save the results": highlights on Drafts Ready and Save Draft, then the end of the canvas.
- Labels "Drafts saved to Airtable" and "The workflow ends here. / Nothing is sent."

**Narration:**

> Stage four: drafting the email.
> Each email address goes through a quality check, and only the ones that pass continue.
> Then, one lead at a time, a second AI step writes an email draft, again with a Groq model, a fixed structure, and a short pause between leads.
> Stage five: the finished drafts are saved back to Airtable.
> One important detail: this workflow doesn't send anything. It ends with a saved draft, which leaves the decision to send with a person.

## Illustrative workflow execution

**Time:** 2:45.73 – 3:04.40  ·  **Composition:** `compositions/run.html`

**On screen:**

- No n8n UI. Amber banner throughout: "ILLUSTRATIVE WORKFLOW EXECUTION · not a recorded run · no real data".
- Seven plain stations: Discover, Collect, Remove duplicates, AI qualifies, Find an email, AI writes a draft, Save to Airtable.
- A token labelled "Sample lead" moves through; a "Duplicate" ghost token drops away; at the email station it forks to Website or Hunter.
- Footnote: "How the workflow works, step by step: an illustration only". No counts, timings or results anywhere.

**Narration:**

> Here's how it all fits together, as an illustration.
> Companies are discovered and collected, duplicates are filtered out, and AI qualifies what's left.
> An email is found, on the website or through Hunter, a draft is written, and everything lands in Airtable.
> This is an illustrative sequence, not a recording of a real run, so there are no real numbers here.

## Sample data and sample draft

**Time:** 3:04.40 – 3:26.50  ·  **Composition:** `compositions/sample.html`

**On screen:**

- Badge throughout: "SAMPLE DATA · ILLUSTRATIVE ONLY".
- Airtable-style mock-up (not a screenshot, labelled "Grid view · Airtable-style mock-up" and "Fictional companies") with the three fictional rows supplied in the brief.
- Ring on row 3: "No email found, so no draft: marked for review (sample)".
- Table gives way to one email card headed "SAMPLE DRAFT · not a real email · never sent", to hello@novatech.example, signed "[Your name]".

**Narration:**

> And here's what the end result could look like, using made-up sample data.
> Each row is a company, with its website, location, AI score, email address and status.
> In this example, no email was found for the third company, so it has no draft and is marked for review.
> And this is a sample of the kind of draft the AI step prepares. It's not a real email, and it was never sent.

## Conclusion

**Time:** 3:26.50 – 3:48.50  ·  **Composition:** `compositions/close.html`

**On screen:**

- Real still S01 faded far back; the five-stage map lights up stage by stage on the spoken words.
- Heading "Five jobs, one automated workflow" and the line "A person still decides what gets sent."
- End card: "AI Lead Generation Engine / An n8n workflow, explained stage by stage". No call to action.

**Narration:**

> So that's the idea.
> Find companies, check them against what you already have, let AI decide which ones are worth contacting, find an email even when the obvious route fails, and prepare a first draft.
> Hours of manual research, brought together in one automated workflow.
> And a person still decides what actually gets sent.
