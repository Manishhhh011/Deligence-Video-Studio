# VIDEO_LOG.md — Deligence real-estate videos

Check this before writing any new script. Never reuse a topic, hook, story situation, proof or ending.

---

## 1. "11:47 PM" — After-hours buyer inquiry (DONE)

- **Topic:** After-hours buyer inquiry → instant reply and showing booked
- **Hook:** "It's 11:47 on a Saturday night and a buyer just asked about your listing. If nobody answers until Monday, you could lose them."
- **Story:** Agent asleep at night; phone lights up with a buyer inquiry; nobody answers until Monday.
- **Workflow steps:** Catch the inquiry → find contact in CRM → AI qualify buyer → match listings → write reply → text showing times → book showing on calendar → update CRM → remind agent
- **Payoff:** By Sunday morning the buyer has a reply and a showing on the calendar ("Sun 8:05 AM").
- **Ending:** "No inquiry waits for Monday. Every detail is in the CRM. Your agents spend their time showing homes."
- **Seam object:** Clock card / inquiry card
- **Note:** Logged as already done at the user's request; details taken from the CLAUDE.md example.

---

## 2. "Sunday, 4 PM" — Open-house sign-in follow-up (DONE 2026-12-10)

- **Topic:** Open-house sign-in → every visitor gets a personal follow-up the same evening, with matching listings
- **Hook:** "Sunday, four PM. Twenty-two people visited your open house today. Which buyer will you lose before you call back?" (83 STRONG)
- **Story:** Agent (long auburn hair, teal jacket) outside an open house with a sign-in tablet → Monday at the desk retyping names, searching homes, typing emails by hand → only 11 of 22 done by Tuesday (shock).
- **Workflow steps:** Open-house sign-in → find contact in CRM (no duplicate) → AI read visitor notes (budget, beds, timing) → match listings → AI write personal email → send at 6:00 PM → update CRM → remind agent
- **Payoff:** Sun 6:15 PM, 22 of 22 visitors followed up; the example buyer asks to see Birch Court on Wednesday (agent cheers at home).
- **Ending:** "Every visitor hears from you the same evening. Nothing gets typed twice. Monday starts with replies, not a pile of names." (Monday-morning desk, inbox of replies)
- **Seam objects:** clock card (Sun 4:00 PM → Tue 10:15 AM → spins back) and the sign-in tablet (becomes the first node)
- **Transitions:** whip (hook → old way), clock spin-back + iris (turn), colour flood (payoff home), push/fade (outro)
- **Voice:** Kokoro am_michael, speed 1.1 · **Files:** projects/open-house-followup/renders/OpenHouseFollowUp.mp4

---

## 3. "One buyer, five agents" — Lead routing (DONE 2026-12-10)

- **Format:** vertical Short, 1080×1920, 30 fps, 57.9 s · semi-realistic illustrated characters drawn in code (option A)
- **Topic:** Lead routing → the right agent is assigned by area, buyer type and who's free, in seconds
- **Hook:** "Your team inbox has one new buyer and five agents. Everyone thinks someone else called. Nobody did. And that's how you lose them." (73 STRONG, Contrarian Flip)
- **Story:** Website lead from Lucia Morales (west side condo, first-time buyer) lands in a shared team inbox; five agents each point at someone else → broker checks the agent list, calendars and team chat by hand → by lunch she's still waiting ("Unassigned · 2 h 53 m", 0 replies).
- **Workflow steps:** Website form lead → find contact in CRM → AI read the request (area, home type, buyer type) → match agents (area + first-time buyers) → check agent calendars → assign agent → text agent the summary → wait for accept (next agent if no reply in 5 min) → update CRM
- **Payoff:** Monday 9:14 AM, Diego is calling Lucia about her first home (lead in 9:12, accepted 9:13).
- **Ending:** "Every lead has an owner in seconds. Nobody wonders who's calling. Each buyer gets the right agent." (Diego and Lucia outside a condo building)
- **Seam object:** the lead card (inbox → old way with racing time → snaps back to 9:12 → dark flood into the canvas)
- **Transitions:** push from below (old way), clock snap-back + colour flood (turn), slide from right (call), cut (outro)
- **Voice:** Kokoro am_michael, speed 1.1 · no music (no source available) · **Files:** projects/lead-routing/renders/LeadRouting.mp4

---

## 4. "Inspection deadline, Friday at five" — Contract deadlines (DONE 2026-12-14)

- **Date:** 2026-12-14 · **Title:** Inspection Deadline Friday 5 PM. Who's Watching? #shorts · **YouTube:** https://youtu.be/lNMoG4gQc7w
- **Format:** vertical Short, 1080×1920, 30 fps, 55 s · toon kit characters
- **Topic:** Offer and paperwork tracking → contract deadlines found, put on the calendar, signatures chased, reminders sent
- **Hook:** "You have five deals under contract, and one inspection deadline closes Friday at five. Miss it, and your buyer could lose every repair. So what's watching the clock?" (72 STRONG, The Question)
- **Story:** Agent (short silver-grey hair, coral jacket) with five example deals; 8 Harbor Street's inspection objection is due Fri 5:00 PM → scrolling a 40-page contract for dates, sticky notes on the screen, a reminder never saved → the clock races Monday → Friday 5:01 PM, "Inspection deadline · passed" (shock).
- **Workflow steps:** Signed contract → AI read contract dates → add deadlines to calendar → update CRM deal → check signatures → send repair request for signature → remind buyer 3 days before → if still unsigned the day before, text the agent to call
- **Payoff:** Wed 2:14 PM, Nina Patel (example buyer) signs the repair request, two days before the Fri 5:00 PM deadline.
- **Ending:** "The contract sets the dates. The reminders send themselves. Your buyer keeps the repairs they negotiated." (agent and Nina outside 8 Harbor Street while a roofer fixes the roof)
- **Seam objects:** clock card (Mon 9:00 AM → Fri 5:01 PM → spins back) and the signed contract (becomes the first node)
- **Transitions:** push from below (old way), clock spin-back + iris (turn), slide from right (payoff), fade/scale (outro)
- **Voice:** Kokoro am_michael, speed 1.1 · no music (no source available) · −16.0 LUFS, true peak −1.6 dBFS · **Files:** projects/contract-deadlines/renders/ContractDeadlines.mp4
- **Note:** a v1 script on "new listing launch → matched buyers texted" was rejected as a duplicate of the open-house shape; that topic is still unused.
