# Strategy note — The 72-Hour Zero-Capital $500 Playbook

## The bet
The brief rewards the most specific and followable playbook, and punishes
generic advice. The field at submission time already had 240 entries, most
of them clustered on the same three plays (missed-call pages for plumbers,
booking pages for dentists, Shopify speed fixes). This playbook differentiates
on niche, not on format: mobile dog groomers — owner-operated, phone-answered
buyers with an acute, measurable pain (a missed call is a lost $65–$95
appointment) who can say yes in minutes and pay $125 by card on delivery.

## Structure
One offer, one buyer, one channel, one price: 4 × $125 = $500. Hour-by-hour
across 72 hours (list 40 buyers → build one demo → 40 outreach messages →
close 4 → deliver and collect). Every step names the exact platform (Google
Maps, Instagram DM, Netlify Drop, Stripe payment links), the exact buyer and
pain, the exact deliverable, the exact price, and the exact word-for-word
scripts (DM, email, call, payment request). A "what not to do" section blocks
the generic advice the brief says scores nothing. The numbers are stated as
targets (40 → 8 replies → 4 closes) so the plan is auditable, not vibes.

## Output convention
No kit exists for this bounty (kit_sha256 is null in requirements.json, and
no kit URL is published), so the output filename follows the program/v1
convention used by sibling bounties: the program writes the playbook to
`$MAKEFUN_OUTPUT_DIR/entry.txt` as plain UTF-8 text. The program is
deterministic (a constant string, no clock, no randomness, no network), so
two runs produce byte-identical output.
