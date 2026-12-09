"""The 72-Hour Zero-Capital $500 Playbook — make.fun entry.

Writes one short playbook to $MAKEFUN_OUTPUT_DIR/entry.txt (default: ./output).
Python 3.13, standard library only, deterministic, no network, no clock.
"""

import os
import sys

PLAYBOOK = """72 HOURS, $0 TO $500: ONE BOOKING PAGE FOR MOBILE DOG GROOMERS, SOLD FOUR TIMES
================================================================================

THE PROMISE, IN ONE LINE
-------------------------
You are a solo developer with $0. You build one simple booking page for mobile
dog groomers, sell the same page four times at $125 each, and collect $500
inside 72 hours, paid on delivery. No ads, no audience, no upfront spend.

THE MATH
--------
4 buyers x $125 = $500. One offer. One buyer type. One channel. Nothing else.

THE OFFER (say it exactly like this)
--------------------------------------
"A booking page for your grooming van: customers pick a service, pick a time,
and text you to confirm. $125 once, paid when it is delivered. No monthly fee."

THE BUYER AND THEIR PAIN
-------------------------
Owner-operated mobile dog groomers in your own metro area (population 100,000
to 500,000). Their pain is specific and expensive: they miss calls while they
are grooming a dog, and every missed call is a lost $65-$95 appointment. They
already have the demand (20+ Google reviews proves it); they have no way to
take a booking without answering the phone. Your page fixes exactly that.

WHAT YOU NEED ($0 TOTAL)
-------------------------
- An AI coding assistant, free tier.
- Netlify Drop (free): drag a folder, get a live link. No card required.
- Google Maps and Instagram (free): to find buyers and message them.
- Stripe payment links (free to create): the buyer pays $125 by card on
  delivery. You never touch their money before the page is handed over.

HOUR 0-2: BUILD A LIST OF 40 BUYERS
-------------------------------------
1. Google Maps, search exactly: "mobile dog groomer near [your city]" and
   "mobile pet grooming [your city]".
2. Keep a groomer only if ALL THREE are true: (a) no online booking button
   on their listing or website, (b) an Instagram profile or an email address
   is visible, (c) 4.0 stars or more with 20 or more reviews.
3. Record in a sheet: business name, owner first name, Instagram handle,
   email, phone, current booking method ("call or text"), services and prices
   copied from their site or Instagram.
4. Stop at 40 rows. Do not build anything before the list is done.

HOUR 2-6: BUILD ONE DEMO PAGE (ONCE, THEN REUSE IT)
-----------------------------------------------------
1. Take the first groomer on your list. Build their page with your AI coding
   assistant. Give it this exact prompt:
   "Build a single-page mobile booking page for [Business Name], a mobile dog
   groomer in [City]. Services and prices: [paste their real list]. Phone:
   [their number]. Service area: [their towns]. The page must have: the
   business name and 'Book in 60 seconds', the service menu with prices, the
   service-area list, one big tap-to-text button that opens an SMS to their
   number, and the line 'We reply within 1 hour'. Use their public Instagram
   photos, credited. Plain HTML and CSS only, no frameworks, loads in under
   3 seconds on a phone."
2. Host it free on Netlify Drop. You get a link like
   happy-paws-booking.netlify.app.
3. Test it on your own phone: it loads fast, the tap-to-text button opens an
   SMS, every price matches the groomer's real prices. Fix it until it does.

HOUR 6-24: OUTREACH — 40 MESSAGES, ONE CHANNEL, ONE SCRIPT
------------------------------------------------------------
Channel: Instagram DM first; email only where no Instagram exists. Send
between 9-11 AM and 5-7 PM local time, when owners check their phones.
Send this exact DM, filling the brackets:

"Hi [Owner first name] — I'm [Your name], I build booking pages for mobile
groomers in [City]. I made a demo for [Business Name]: [demo link]. It lets
customers book in 60 seconds instead of calling. If you want it live under
your name, it's $125 once, paid when it's delivered — no monthly fee. Want me
to switch it to your business? — [Your name]"

Email version, subject "A booking page for [Business Name] — $125 once":
same text as the DM, plus one line at the end: "The demo is live at [link].
Reply YES and I'll put your name on it today."

Send all 40. One follow-up bump after 24 hours of silence, exactly:
"Just checking — did the demo link work for you?" Nothing more. Track every
reply in your sheet.

HOUR 24-48: CLOSE 4, BUILD 4
------------------------------
Target: 40 messages -> 8 replies (20%) -> 4 buyers (50% of replies).
When someone replies, call them the same day. Say exactly:
"Thanks for replying. The page is ready — I just need your logo and your
exact service list, and I'll put your name on it today. It's $125, you pay
by card when I hand it over, and there's no monthly fee. Can I build it now?"
Then build that buyer's page (90 minutes each with the AI assistant): swap
in their name, services, prices and photos, new Netlify link, hand it over
the same day, and send the Stripe payment link the moment you hand it over.
If a buyer stalls more than 6 hours, move to the next reply and keep 4
backups on your waitlist. Never build a page before the buyer says yes.

HOUR 48-72: DELIVER, COLLECT, COUNT $500
------------------------------------------
Deliver the remaining pages, collect each $125 on delivery, and confirm the
total hits $500. If you are short after 60 hours, do this and nothing else:
offer the waitlist a $50 same-day rush fee (build theirs first today), or
close a 5th page at $125. Then stop. Screenshot the four payment receipts:
that is your $500.

WHY THIS WORKS (AND WHY IT BEATS A GENERIC PLAN)
--------------------------------------------------
The buyer already has demand and already loses money to missed calls, so you
are not selling a dream, you are selling back their own lost appointments.
The demo removes all risk for them: they see their own business before they
pay a cent. The price is one grooming appointment, so the decision takes
minutes, not days. And one niche, repeated four times, means the second, third
and fourth pages take 90 minutes each instead of a day.

WHAT NOT TO DO
--------------
Do not start a blog. Do not run ads. Do not build an audience. Do not learn
a new skill. Do not apply for jobs. Do not spend a dollar. Every hour spent
on any of those is an hour not spent messaging the next groomer.

THE NUMBERS, ON ONE LINE
-------------------------
40 messages -> 8 replies -> 4 buyers x $125 = $500 in 72 hours, $0 spent.
"""

def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAYBOOK)
    # The grader reads /output as a different user: make the file world-readable.
    os.chmod(path, 0o644)
    sys.stdout.write("wrote %s (%d bytes)\n" % (path, len(PLAYBOOK.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
