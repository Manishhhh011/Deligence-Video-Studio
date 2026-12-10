# Narration script: AI Lead Generation Engine (n8n workflow explainer)

Final, as voiced. Voice: Kokoro `am_fenrir` at speed 0.95. Total video length 3:48.50. Times are positions in the final video.

Pronunciation spellings given to the voice (captions keep the normal spelling): n8n → "N 8 N", Apify → "Appafy", Groq → "Grok", Airtable → "Air-table".

## Hook (Hook A, as approved)  (0:00.00 – 0:08.10)

- `0:00.64` You're wasting hours on leads you should never contact.
- `0:03.01` This 48-node n8n workflow lets AI make that call.
- `0:06.00` But watch what happens when a company has no email.

## The problem  (0:08.10 – 0:23.37)

- `0:08.55` Finding companies to contact is rarely the hard part.
- `0:11.15` The hard part is everything that comes after.
- `0:13.01` For every company, someone has to check if it's already on your list, decide if it's a good fit, find a real email address, and write a first message.
- `0:19.41` For a few companies, that's fine. For hundreds, it becomes a full-time job.

## Meet the workflow  (0:23.37 – 0:43.20)

- `0:23.82` This is the real workflow, called AI Lead Generation Engine, built in n8n.
- `0:27.86` In n8n, each box on the canvas does one job and passes its results to the next.
- `0:32.48` This workflow links forty-eight of those boxes together.
- `0:35.11` Instead of walking through every box, we'll follow it in five stages: find companies, filter and qualify them, find an email, draft a message, and save the results.

## Stage 1: Find companies  (0:43.20 – 1:15.93)

- `0:43.65` Stage one: finding companies.
- `0:45.58` The workflow has two starting points, a schedule and a second trigger, and both feed into one settings step.
- `0:50.62` From there, it searches for companies in places like LinkedIn job listings and Google Maps.
- `0:54.79` The searches run through Apify, a service that runs web scrapers in the cloud.
- `0:59.79` Job listings are a useful signal, because a company that's hiring is often a company that's growing.
- `1:05.00` The Maps search takes longer, so the workflow starts it, waits, checks whether it has finished, and keeps checking until it has.
- `1:10.90` Each source returns data in its own format, so the results are reshaped into one format and merged into a single list.

## Stage 2: Filter and qualify  (1:15.93 – 1:50.73)

- `1:16.40` Stage two: filtering and qualifying.
- `1:18.46` First, the combined list is cleaned up and compared with the companies already stored in Airtable.
- `1:22.47` Anything already there is dropped, and only new companies are saved.
- `1:26.05` That matters, because the next step uses AI, and there's no point spending AI calls on a company you already have.
- `1:31.94` Each new lead then goes, one at a time, to an AI step powered by a Groq language model.
- `1:36.43` The AI answers in a fixed structure, so the rest of the workflow can read its answer reliably.
- `1:40.91` Between leads, the workflow pauses for fifteen seconds, so it doesn't send requests too fast.
- `1:45.57` When every lead is done, a score is written back to Airtable, and only the qualified leads move forward.

## Stage 3: Find an email (with the Hunter fallback)  (1:50.73 – 2:21.93)

- `1:51.19` Stage three: finding an email address. This is the part from the beginning.
- `1:55.41` If a company has a website, the workflow loads its homepage and looks for an email address on it.
- `1:59.67` If it finds one, that lead moves straight on.
- `2:01.83` But what if there's no email on the site? Or no website at all?
- `2:04.96` Those leads aren't thrown away. Both cases are collected in one place and sent to a fallback: Hunter, an email-finding service that searches by company domain.
- `2:13.09` The workflow picks a contact from Hunter's results and keeps only the leads where an email was found.
- `2:17.32` Then the website route and the Hunter route join back together, into one list of leads that have an email.

## Stages 4 and 5: Draft a message, save the results  (2:21.93 – 2:45.73)

- `2:22.39` Stage four: drafting the email.
- `2:24.21` Each email address goes through a quality check, and only the ones that pass continue.
- `2:28.29` Then, one lead at a time, a second AI step writes an email draft, again with a Groq model, a fixed structure, and a short pause between leads.
- `2:35.70` Stage five: the finished drafts are saved back to Airtable.
- `2:39.18` One important detail: this workflow doesn't send anything. It ends with a saved draft, which leaves the decision to send with a person.

## Illustrative workflow execution  (2:45.73 – 3:04.40)

- `2:46.20` Here's how it all fits together, as an illustration.
- `2:48.50` Companies are discovered and collected, duplicates are filtered out, and AI qualifies what's left.
- `2:54.38` An email is found, on the website or through Hunter, a draft is written, and everything lands in Airtable.
- `2:59.67` This is an illustrative sequence, not a recording of a real run, so there are no real numbers here.

## Sample data and sample draft  (3:04.40 – 3:26.50)

- `3:04.84` And here's what the end result could look like, using made-up sample data.
- `3:08.58` Each row is a company, with its website, location, AI score, email address and status.
- `3:14.26` In this example, no email was found for the third company, so it has no draft and is marked for review.
- `3:20.42` And this is a sample of the kind of draft the AI step prepares. It's not a real email, and it was never sent.

## Conclusion  (3:26.50 – 3:48.50)

- `3:26.95` So that's the idea.
- `3:28.23` Find companies, check them against what you already have, let AI decide which ones are worth contacting, find an email even when the obvious route fails, and prepare a first draft.
- `3:39.12` Hours of manual research, brought together in one automated workflow.
- `3:43.78` And a person still decides what actually gets sent.
