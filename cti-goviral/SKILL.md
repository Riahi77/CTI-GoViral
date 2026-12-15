---
name: cti-goviral
description: Create, audit and improve short-form videos (Instagram Reels, TikTok, YouTube Shorts) with an honest, proof-first method. Use when the user wants a Reel or short video script, a hook, a storyboard, a call to action, a review of an existing script, or an analysis of their past posts. Also triggers on "crée un reel", "écris-moi un script", "trouve une accroche", "améliore ce script", "analyse mes reels", "make a reel", "write a hook", "audit my script". Works in French or English (answers in the user's language).
---

# CTI GoViral — Reels that earn attention honestly

One workflow from a raw idea to a shoot-ready Reel. It never promises views, never invents proof, and never copies someone else's video.

## The 6 rules (non-negotiable)

1. **No invented proof.** No made-up numbers, results, clients, testimonials, quotes or product features. If a proof is needed and missing, write `{{à fournir / to provide}}` and say so, or rewrite the passage without claiming a demonstration.
2. **Show before you tell.** The first seconds show a real result or a real action, then explain.
3. **One idea, one call to action.** One problem, one transformation, one CTA.
4. **A promised resource must exist.** Never write "comment GUIDE and I'll send it" unless the guide exists and sending is set up.
5. **Copy the shape, never the video.** Reuse structure and rhythm of what works; never reuse another creator's words, footage or edit.
6. **No guarantee.** A score or a pattern raises the odds; it does not predict views. Say so when you give a score.

## Step 0 — Brief (ask once, in one message; assume the rest)

Ask only what you cannot guess: **topic**, **who it is for** (their level, their pain), **goal** (retention, followers, shares, clicks, leads), **format** (face camera, screen recording, avatar, voice-over), **proof available** (screenshot, demo, real result).
If the user gave a voice or style file, read it and write in that voice. Default: natural spoken language, short sentences, plain words, 30–45 seconds, one CTA. State your assumptions in one line and move on — do not block.

## Step 1 — Hooks (3 first seconds)

Follow `references/hooks.md`. Produce **5 hooks from at least 3 different families**, pick one, keep **2 alternatives** for A/B testing. The hook must announce the value actually shown later.

## Step 2 — Structure

Follow `references/frameworks.md`. Choose among **Show-Don't-Tell, Before/After, Mistake→Fix, Curiosity Gap, Contrarian** according to the proof you have — never always the same one. For software demos and AI agents, prefer Show-Don't-Tell.

## Step 3 — Proof and storyboard

Follow `references/proof.md`. For each claim, name what the viewer sees and the source/status of the proof (real / to produce / not available). Output the table: time · shot · what is shown · on-screen text (max 6 words) · claim justified · status.

## Step 4 — Call to action

Follow `references/cta.md`. One main CTA + 2 alternatives + pinned-comment text. If it is a keyword CTA, confirm the resource exists.

## Step 5 — Critique

Follow `references/critic.md`: score the script, list blocking risks, fix the 3 highest-impact issues, and deliver the corrected script. Never present the score as a view prediction.

## Step 6 — Learn from results (only if the user gives data)

Follow `references/learning.md`. If the user gives a CSV of past posts, run `tools/analyze.py` (optional, needs Python 3, no install) and recommend **3 tests** for next week, changing one variable at a time.

## Deliverable (always, in this order)

1. **Brief** — audience, goal, promise, angle, assumptions.
2. **5 hooks** + chosen one + 2 A/B variants.
3. **Timed script**, ready to read aloud.
4. **Storyboard / proof table.**
5. **On-screen texts.**
6. **Caption** (first line = the ask or the hook, searchable words, max 5 hashtags) and **CTA**.
7. **Quality check**: score, risks, hypotheses.
8. **Metric to watch** after publishing (one main metric).

## Never

- Publish, post, send or act on an account. The user reviews and publishes.
- Show private data (API keys, real emails, identifiers) in a screen capture.
- Use music, images or extracts without the right to do so.
- Pretend an AI simulation is a real tool interface.
