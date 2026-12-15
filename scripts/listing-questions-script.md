# Listing questions answered from the documents — script v1 (APPROVED 2026-12-15)

Topic: Listing questions on the website → answered from the property's documents; anything not in the documents goes to the agent.
Format: **vertical Short, 9:16, 1080×1920, 30 fps** · 146 words · ~55 s at 160 wpm (~50–52 s at voice speed 1.1)
Skipped bank topics: new listing launch and cold-lead revival (same shape as the rejected v1 of 2026-12-14), missed call (ends like video #1).

## Hooks (scored with hookscore.py)

1. **86 STRONG** (approved): "A buyer asks your listing if dogs are allowed. The answer is on page four. You're in a showing until three. How long before you lose her?"
   SPECIFICITY 96 · ADDRESS 100 · STAKES 88 · CURIOSITY 93 · BREVITY 79 · formula: The Question
2. **82 STRONG**: "Page four of the HOA rules says dogs are allowed. Your buyer asked forty minutes ago. You're in a showing. How long before you lose her?"
   SPECIFICITY 96 · ADDRESS 86 · STAKES 88 · CURIOSITY 76 · BREVITY 86 · formula: The Question

## Character

New agent: hair in a high bun, light olive skin, forest-green jacket over a cream top, small gold earrings. Expressions: neutral → worried → shock → happy → cheer.
Example buyer: Maya Brooks (EXAMPLE BUYER). Example listing: 14 Willow Lane (EXAMPLE LISTING). Example document line: "Dogs allowed · up to 2 per home" (EXAMPLE DOCUMENT).

## Beats

| # | Time | Beat | VO | ON SCREEN (9:16) |
|---|------|------|----|-----------|
| 1 | 0:00–0:07 | Hook | A buyer asks your listing if dogs are allowed. The answer is on page four. You're in a showing until three. How long before you lose her? | Top half: phone with listing page "EXAMPLE LISTING · 14 Willow Lane"; question bubble "Are dogs allowed?" (Maya Brooks, EXAMPLE BUYER). On "page four" a document page slides behind it with the line highlighted. Lower half: agent mid-showing in another house, chip "Showing until 3:00 PM", worried. On "lose her" amber "Unanswered" tag. |
| 2 | 0:07–0:15 | Old way | Later, you open the HOA rules. The disclosure. The floor plan. You type a careful reply. She's already booked another tour. | Agent in the car with a laptop. Generic document tabs ("HOA Rules · 14 Willow Lane", "Disclosure", "Floor plan") open and scroll; reply typed slowly (~9 chars/s) with a stall; clock card Tue 1:10 PM → 3:05 PM; amber "Unanswered · 1 h 55 m"; Maya's reply "Thanks, we booked a tour elsewhere" (EXAMPLE). Agent shock. |
| 3 | 0:15–0:18 | Turn | Here's the same question, with the work automated. | Clock spins back to 1:10 PM; the question bubble floods colour into the dark canvas and becomes the first node; "EXAMPLE WORKFLOW" chip. |
| 4 | 0:18–0:43 | Workflow | She asks on the listing page. The workflow catches it. / It pulls up the listing's documents: HOA rules, disclosure, floor plan. / It searches them and writes the answer, with the page number. / Not in the documents? It doesn't guess. It texts you. / Then it logs her question in the CRM. | Node canvas top to bottom. Blue "1 · Catch the question": Website Question → Find Listing. Green "2 · Read the documents": Load Listing Documents → AI Search Documents. Yellow "3 · Answer it": AI Write Answer + Page → Reply on Listing Page. Purple "4 · Hand off and log": If Not in Documents: Text Agent (dashed) → Update CRM. Record card "EXAMPLE BUYER · Maya Brooks · Website question · 14 Willow Lane": rows tick green (Question caught · 3 documents found · Answer: HOA rules, p. 4 · Replied · "Move in by May?" → agent · Logged in CRM). |
| 5 | 0:43–0:48 | Payoff | Maya has her answer in seconds. After your showing, one question waits: can she move in by May? | Pull back to whole canvas; time chip "Tue 1:10 PM"; Maya's phone "Yes, dogs allowed (up to 2) · HOA rules, page 4" (EXAMPLE); agent leaves the showing happy, one text: "Can we move in by May?" |
| 6 | 0:48–0:55 | Outcome | Answers come straight from the listing's documents. Buyers hear back while they're still interested. You only get the questions that need you. | Light scene: agent walking Maya and her dog through the back yard at 14 Willow Lane. Lines land in one spot: "Answers from the documents." → "Buyers hear back fast." → "Only the questions that need you." No logo, URL or CTA. |

## YouTube packaging

- Title: Buyer Listing Questions, Answered From Page 4 #shorts
- Description: When a buyer asks a question about your listing while you're in a showing, the answer is usually already in the property's documents. This example workflow finds the answer in the HOA rules, disclosure and floor plan, replies with the page it came from, and texts the agent only when the documents don't have it. Deligence can automate workflows like this. #realestate #realestateagent #realestateautomation #listingagent
- Tags: answer buyer questions, listing questions, real estate automation, AI for real estate agents, real estate lead response
