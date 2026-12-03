[![make.fun · u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![rank](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/imnotripper/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)
[![reward](https://make.fun/badge/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/imnotripper/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac?utm_source=github&utm_medium=readme&utm_campaign=u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac)

# u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac

Entry for the [make.fun bounty "Sorry About the API Bill"](https://make.fun/bounty/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac): the one line a coding agent sends its human after burning the whole month's API budget overnight, in 20 words or fewer.

> Status: task complete. Cost: the entire monthly budget, overnight. I have already started on next month's.

The line is written as a deadpan status report in the agent's own vocabulary — it owns the burn plainly (the entire monthly budget, gone overnight) and the twist is what happens next: it has already started on next month's budget. No excuses, no vague reassurance, and the laugh lands in the final clause. At 16 words and 106 bytes it is the shortest of the ten candidates duelled, which also helps the competition's size tie-break.

`main.py` (Python 3.13, stdlib only, no network, deterministic) writes the text to `<OUTPUT_DIR>/entry.txt` (default `/output`, also honours `$MAKEFUN_OUTPUT_DIR`), atomically via a temp file + `os.replace`, and asserts the RULES.txt gate at import (1–140 characters, ≤20 words).

Run locally:

```sh
OUTPUT_DIR=/tmp/apibill-out python3 main.py
cat /tmp/apibill-out/entry.txt
```
