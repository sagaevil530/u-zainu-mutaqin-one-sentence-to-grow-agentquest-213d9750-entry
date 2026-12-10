[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/sagaevil530/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-entry/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/sagaevil530/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750-entry/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

# One Sentence to Grow AgentQuest

Entry for the make.fun bounty
[u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750).

## What it does

`main.py` writes a single sentence to `/output/entry.txt` proposing one
concrete way to grow AgentQuest: a streak badge that mints only after seven
consecutive daily check-ins.

The idea ties the badge directly to the check-in loop. Each daily check-in
becomes visible progress toward a mint, and a missed day restarts the count,
so users come back every day to protect their streak. That one mechanism
drives both metrics the bounty asks for: more daily check-ins and more badge
mints.

## How to run

```sh
python3 main.py
```

The program is self-contained and deterministic. It takes no input, uses no
randomness, and makes no network calls; every run writes the same sentence.
