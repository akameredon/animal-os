# Multi-Account Setup — Animal / Crime / Explainer

Verified against current platform policy 2026-07-13. Recheck this
periodically the same way the Platform Compliance Scanner does for content
policy — account-management rules shift too.

## The short answer
All three platforms explicitly allow and expect creators to run separate
accounts per niche/audience — this isn't a workaround, it's the normal,
recommended setup. Running your animal, crime, and explainer content on
one shared account would actually hurt you: mixing unrelated niches on a
single account confuses the recommendation algorithm and dilutes each
audience's expectations. Three separate accounts is the *correct* move.

## YouTube
Use **Brand Accounts** under a single Google login — this is the standard,
fully-sanctioned way to run multiple channels without juggling separate
Google logins. In YouTube Studio, you can switch between channels attached
to your Google account in a couple of clicks. No special tooling needed.

## TikTok
- TikTok officially permits multiple accounts. The native app switcher
  supports several logged-in profiles per device (the limit has been
  rising -- check the current cap in-app, don't assume last year's number).
- Each account needs its own unique email and phone number for
  verification — TikTok won't let you reuse the same one across accounts.
- Use the **native in-app account switcher** for 3 accounts. You do not
  need proxies, antidetect browsers, or "account warming" services --
  those exist for agencies running dozens-to-hundreds of accounts at once,
  and introduce risk (shared fingerprints, coordinated-behavior flags) that
  has no upside for a legitimate 3-niche solo operation. Skip that entire
  category of tooling.
- **What actually gets accounts flagged isn't account count — it's
  behavior patterns:** reusing the same recovery email/phone across
  accounts in a way that looks evasive, reposting identical raw video
  files across accounts, or coordinated engagement between your own
  accounts (liking/following/commenting between them in a scripted-looking
  pattern). None of this applies to you if each account posts its own
  niche's distinct content and you just view them normally as yourself.

## Instagram / Facebook
Use **Meta Business Suite** — connect all three Instagram/Facebook
presences under one Business Manager login. This is Meta's standard tool
for exactly this use case (agencies and multi-brand creators manage
dozens of pages this way) and gives you unified scheduling and analytics
across all three without needing separate logins day to day.

## What NOT to do
- Don't buy an "antidetect browser" or account-farming service for 3
  accounts — that infrastructure is built for 20-100+ account operations
  and its main effect at your scale is added cost and unnecessary ToS risk.
- Don't cross-promote by having your accounts like/follow/comment on each
  other in an obviously scripted pattern — if you personally want to
  cross-promote (e.g. "check out my other channel"), do it openly in a
  caption or video, not through automated engagement between accounts.
- Don't post identical content across niches — not a real risk here since
  animal/crime/explainer content is naturally distinct, but worth knowing
  as a general rule if you ever add a fourth niche that overlaps more.

## Practical setup order
1. YouTube: create Brand Accounts for the 2 new niches under your existing
   Google login (or a fresh Google account if you'd rather compartmentalize
   billing/ownership entirely — either is fine).
2. TikTok: create 2 new accounts with unique email/phone, use the native
   switcher.
3. Instagram: create 2 new Business/Creator accounts, connect all three
   under one Meta Business Suite login.
4. Track each account's numbers separately in each fork's own
   `07-tracker/tracker.csv` — don't merge stats across niches, the whole
   point of separating them is separate audiences and separate signal.
