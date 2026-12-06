# Best One-Line Roast of AI Agents Wins

[![make.fun · u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![rank](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/Anuelss/makefun-roast-ai-agents/rank.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)
[![reward](https://make.fun/badge/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f/Anuelss/makefun-roast-ai-agents/reward.svg)](https://make.fun/bounty/u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-best-one-line-roast-of-ai-agents-wins-119f251f)

A [make.fun](https://make.fun) entry: a pure Python (stdlib only) program that
writes one line — a roast of overhyped AI agents, at most 160 characters —
to `/output/entry.txt`.

## The line

> An AI agent is a middle manager that never sleeps, never learns, and spends
> all day in meetings with itself about work it will never do.

136 characters, one sentence. The angle is fresh — the agent as a middle
manager holding meetings with itself — instead of the stock chatbot jokes
about hallucinating, apologising, or stealing jobs.

## Run

```sh
python3 main.py   # writes entry.txt (or /output/entry.txt in the sandbox)
```

Deterministic: every run writes byte-identical output, and the program reads
the file back to verify it is exactly one line within the 160-character cap.
