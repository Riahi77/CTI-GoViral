# CTI GoViral — a Claude skill for your Reels

*Version française : [LISEZ-MOI.md](LISEZ-MOI.md)*

A skill for **Claude Code** and **Claude** that helps you write Reels, TikToks and Shorts without inventing proof: hooks, timed script, storyboard, call to action, quality check, and an analysis of your results.

**What it does not do:** it never promises views, never copies anyone's video and never posts for you.

## Install (Claude Code)

1. Click **Code → Download ZIP** on this page and unzip it (or `git clone` the repo). Inside, take the folder `cti-goviral`.
2. Copy that folder into:
   - **Windows:** `C:\Users\YOUR_NAME\.claude\skills\` (all projects), or `.claude\skills\` at the root of a project;
   - **Mac / Linux:** `~/.claude/skills/`.
3. Restart Claude Code. The skill is called `cti-goviral`.

## Use

Just write what you want:

> Create a 35-second Reel about [TOPIC], for [AUDIENCE], goal [followers / shares / clicks].

> Audit this script: [SCRIPT]

> Here is the CSV of my last Reels, what should I test next week?

For results analysis, prepare a CSV with at least `reel_id` and `views` (more columns = more ratios: `reach, shares, saves, likes, comments, profile_visits, follows`). The `tools/analyze.py` helper needs Python 3 and installs nothing.

## The method's rules

1. No invented proof: no fake numbers, testimonials or features.
2. Show before you explain.
3. One idea, one call to action.
4. A promised resource must exist.
5. Copy the shape of a video that works, never the video itself.
6. No view guarantee: a score raises the odds, it predicts nothing.

You review and publish yourself: the skill never touches an account.

## License / Licence

MIT — see [LICENSE](LICENSE). Made by [Cloud Tech Innovation](https://www.cloudtechinnovation.com).
