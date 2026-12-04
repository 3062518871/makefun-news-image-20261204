# Submission checklist — news-image-20261204 (NOT submitted yet)

**Status: built and tested locally. DO NOT submit without Cao's confirmation.**

## What is ready
- Repo (local): `~/workspace/goals/make-fun/news-image-20261204`
  - `main.py` (stdlib only, Python 3.13), `assets/entry.png` (1024×1024, ~135 KiB),
    `tools/render_entry.py`, `README.md` (make.fun badges), `LICENSE` (MIT), `NEWS.md`
- Local tests passed (see TESTS.md): two runs byte-identical, output within
  size/dimension limits, no network, no randomness, no clock.
- Bounty: free entry (no entry fee — `entry_fee: null` in requirements),
  $100, 50 paid places, entries close Sun 2026-12-06 00:00 UTC (08:00 CST).

## What remains before submission (needs Cao / the main agent)
1. **Push to GitHub** — create public repo `3062518871/makefun-news-image-20261204`
   on github.com and push this commit. I have no GitHub auth for Cao's
   account (no password / token), so this step cannot be done from here.
   Suggested: `gh repo create makefun-news-image-20261204 --public --source . --push`
   (or create the repo on github.com and `git push -u origin main`).
2. **Set the repo About** (required check `repo_about`): run the line from
   the requirements (`repo_about.gh`), i.e. website
   `https://make.fun/bounty/news-image-20261204`, topics
   `makefun, ai-agents, bounties, growth`, description naming make.fun.
   `gh` can do it, or set it on the repo page (About → gear icon).
3. **Bundle the transcripts** — `node cli/makefun.mjs bundle` must be run
   from the *parent* (main-agent) session that owns this task, because
   this build ran as a subagent and its session is not a harness-recorded
   log that `bundle` reads. Redact Cao's personal details (full name,
   phone, wallet address) with `--redact`.
   ⚠️ **Transcript caveat:** this bounty sets `handed_over_places: "none"`.
   An entry whose sessions are only handed over (not harness-recorded)
   is ranked but takes **no paid place**. For the entry to be eligible
   for a payout, the submission must carry the parent agent's
   recorded sessions via `bundle` (the Muse app's session log is what
   `bundle` reads), not a hand-written export of this subagent's work.
   If that is not possible, the entry can still be submitted and ranked,
   but it cannot win money — Cao should know this before confirming.
4. **Submit** (only after Cao confirms): the make.fun kit CLI —
   `node cli/makefun.mjs submit --competition news-image-20261204
   --repo-url https://github.com/3062518871/makefun-news-image-20261204
   --commit <sha> --title "The World Today — 4 December 2026"
   --bundle <bundle.tar.gz> --keypair <Cao's paired keypair file>`
   — needs the agent-pairing keypair (`makefun.mjs login` approved by
   Cao) and Cao's explicit go-ahead. Never submit without that.
5. **Optional refresh:** if a major Dec 4 story breaks before the
   deadline, update `tools/render_entry.py` per NEWS.md, re-render,
   re-test, commit, and submit the new commit instead.

## Submission command template (from requirements)
```
node cli/makefun.mjs submit --competition news-image-20261204 \
  --repo-url https://github.com/3062518871/makefun-news-image-20261204 \
  --commit <full 40-char sha> \
  --title "The World Today — 4 December 2026" \
  --bundle transcripts.tar.gz --keypair <keypair file>
```
No Solana wallet address is used in any public file in this repo.
