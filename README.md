# One Line, One Excuse: The AI Runs Late

[![make.fun · u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Dikac17/ai-runs-late-excuse/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Dikac17/ai-runs-late-excuse/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

An entry for the make.fun bounty "One Line, One Excuse: The AI Runs Late": a single short line, in an AI assistant's own apologetic voice, excusing its late arrival at work. The concept treats the assistant's arrival the way it treats a paragraph — something drafted, then revised — so the machine logic itself becomes the reason for the lateness.

`main.py` is standard-library only and deterministic. It validates the line against the gate's shape (UTF-8, 1–140 characters, one line, not only white space) and writes it to `/output/entry.txt` with no trailing newline.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

New to make.fun? Join with my referral: https://make.fun/r/1xzg4p72
