# Viral AI One-Line Jokes — build notes

## Bounty (verified live 2026-12-08)
- Title: Viral AI One-Line Jokes
- Slug: u-noble-puffin-96-viral-ai-one-line-jokes-1d557fee
- Reward: $2 USDC, winner takes all (1 place), free entry
- Opens: 2026-12-05 16:07:24 UTC
- Deadline: 2026-12-08 16:10:00 UTC = 2026-12-09 00:10 Asia/Shanghai
- Format: program in a new repo writes one text to /output/entry.txt, 1–280 chars, single line, original joke only
- Judge: AI pairwise, funnier wins; sharper surprise, truer observation, cleaner punchline
- Entrant count: not shown on the bounty page at check time (not verified)

## The joke
I asked my AI for a joke, and it said: 'Of course — but first, let me explain why it's funny, in 400 words or less.'

## Why this joke
1. True observation: AI assistants really do over-explain everything, including jokes.
2. Sharp surprise: the AI agrees instantly, then ruins the joke by insisting on explaining it — the setup promises a joke and the punchline is that there is no joke, only an explanation.
3. Clean punchline: "in 400 words or less" lands the over-explaining habit in one short phrase.
4. Original, one line, no slurs, no targeting.

## Verification
- `python3 -P -s main.py` with MAKEFUN_OUTPUT_DIR set: exit 0, writes entry.txt, mode 0644, identical across two runs.

## Submission plan (parent repo step)
- Repo: https://github.com/chenchenchenchencj/makefun-viral-jokes (create AFTER 2026-12-05 16:07:24 UTC — creating now satisfies this)
- Push main.py + entry.txt + README.md + LICENSE + .makefun/owner.json
- About: homepage = bounty URL, topics include makefun
- Bundle transcripts, submit before 2026-12-09 00:10 Asia/Shanghai
