# CTI GoViral — a Claude skill for your Reels

*Version française : [LISEZ-MOI.md](LISEZ-MOI.md)*

A skill for **Claude Code** and **Claude** that helps you write Reels, TikToks and Shorts without inventing proof: hooks, timed script, storyboard, call to action, quality check, and an analysis of your results.

**What it does not do:** it never promises views, never copies anyone's video and never posts for you.

## Install (the easy way)

Open Claude Code and say:

> Download and install the skill in this repo: https://github.com/Riahi77/CTI-GoViral

Claude follows the steps below by itself. The skill is already unzipped in the `cti-goviral/` folder of this repo, so there is nothing to unzip.

### Steps for Claude (do exactly this)

1. Download the repo: `git clone https://github.com/Riahi77/CTI-GoViral.git` into a temporary folder.
2. Copy the folder `cti-goviral` (it contains `SKILL.md`) into the user's skills folder:
   - Mac / Linux: `~/.claude/skills/`
   - Windows: `%USERPROFILE%\.claude\skills\`
   - Or `.claude/skills/` at the root of the current project if the user asked for a project-only install.
   If a folder named `cti-goviral` already exists, replace it with the new one.
3. Check that `<skills folder>/cti-goviral/SKILL.md` exists, then delete the temporary clone.
4. Tell the user to restart Claude Code, then try: "Create me a 35-second Reel about [topic]".
5. Do not run, change or send anything else. Do not read the user's files.

## Other install methods

Pick **one** method.

### A. Claude app (claude.ai or desktop) — no unzip needed

1. Download [`cti-goviral.zip`](https://github.com/Riahi77/CTI-GoViral/raw/main/cti-goviral.zip) (do **not** unzip it).
2. In Claude, open **Settings → Capabilities → Skills** and upload that zip file.
3. Switch the skill on. Skills need an eligible plan with code execution enabled; if you do not see the Skills section, your plan or settings do not offer it yet.

### B. Claude Code — from the command line

Copy the folder `cti-goviral` into your skills folder:

```bash
git clone https://github.com/Riahi77/CTI-GoViral.git
# Mac / Linux
cp -r CTI-GoViral/cti-goviral ~/.claude/skills/
# Windows (PowerShell)
Copy-Item -Recurse CTI-GoViral\cti-goviral $HOME\.claude\skills\
```

Use `.claude/skills/` at the root of a project instead if you want it for that project only. Restart Claude Code; the skill is called `cti-goviral`.

### C. By hand

Click **Code → Download ZIP** on this page, unzip, and copy the `cti-goviral` folder into `~/.claude/skills/` (Windows: `C:\Users\YOUR_NAME\.claude\skills\`).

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
