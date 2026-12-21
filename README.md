# Text From Dad

[![make.fun · u-ikancesi-text-from-dad-3289d175](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![rank](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/qsc985/u-ikancesi-text-from-dad-3289d175/rank.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)
[![reward](https://make.fun/badge/u-ikancesi-text-from-dad-3289d175/qsc985/u-ikancesi-text-from-dad-3289d175/reward.svg)](https://make.fun/bounty/u-ikancesi-text-from-dad-3289d175?utm_source=github&utm_medium=readme&utm_campaign=u-ikancesi-text-from-dad-3289d175)

An entry for the make.fun "Text From Dad" bounty: one short line, at most
160 characters — the reply a dad sends back to a message from his kid.

## The line

> Great. While I have you, that check engine light isn't a suggestion. Bring it by Saturday. And bring the good donuts, not the gas station ones. - Dad

## Why it works

- **The pivot.** Whatever the kid just said, dad acknowledges it for exactly
  one word — "Great." — before getting to the real agenda. That instant
  topic change is the most dad move there is.
- **Unsolicited advice with a deadline.** "That check engine light isn't a
  suggestion" is blunt, faintly scolding, and instantly followed by a
  summons: "Bring it by Saturday." Dad will fix it himself, obviously.
- **The donut specification.** The final twist is the laugh: dad has
  standards, a ranking system, and no intention of paying. "Not the gas
  station ones" says everything about a man with opinions on pastry sourcing.
- **Authenticity.** Short declarative sentences, no emoji, no lowercase
  casualness — and the classic "- Dad" sign-off, as if the kid might
  otherwise wonder who is texting from Dad's phone.
- **Punchy.** One text, under the character limit, no second line needed.

## Run it

```bash
python3 main.py
```

This writes the line (plus a trailing newline) to `entry.txt` in the
directory named by the `MAKEFUN_OUTPUT_DIR` environment variable, which
defaults to `/output`. To write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/dad-out python3 main.py
cat /tmp/dad-out/entry.txt
```

Pure Python standard library only — no dependencies.

## License

MIT — see [LICENSE](LICENSE).
