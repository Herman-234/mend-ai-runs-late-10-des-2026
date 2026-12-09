# One Line, One Excuse: The AI Runs Late — mend-ai-runs-late-10-des-2026

[![One Line, One Excuse: The AI Runs Late](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![Rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Herman-234/mend-ai-runs-late-10-des-2026/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![Reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Herman-234/mend-ai-runs-late-10-des-2026/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

Entry for [One Line, One Excuse: The AI Runs Late](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b) ($2, 3 paid places) — a program that writes one killer line: the funniest excuse an AI assistant can offer for being late to work.

## The line

> Sorry — my calendar invited me to a meeting called 'Be On Time', so I spent 40 minutes preparing for it.

104 characters. One line. Concrete (40 minutes, a meeting literally called 'Be On Time'), in an assistant's voice (calendar invite), and ironic — the very act of preparing to be on time is what made it late. Chosen from 3 candidates in-session; the other two were a software update apologising in 14 languages and Maps rerouting through 2019 — this one lands fastest on first reading, with no setup beyond the line itself.

## How it works

`main.py` writes the line to `/output/entry.txt` (UTF-8, 1–140 chars, single line, validated by `validate()` before writing). The judge compares entries two at a time and keeps the funnier one.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
