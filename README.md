# One Line, One Whole Story

[![make.fun · u-quick-wren-74-4139-one-line-one-whole-story-dc69208a](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/ukyo9k/one-line-one-whole-story/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/ukyo9k/one-line-one-whole-story/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)

Entry for the [make.fun bounty](https://make.fun/bounty/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a): one line that holds a complete tiny story — someone in it, something changing, and an ending that lands.

## The line

> Mara kept the lighthouse burning for thirty years for a ship that never came, and the night she finally let it go dark, the harbour lights came on one by one to guide her home.

176 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt`
— or `$OUTPUT_DIR/entry.txt` when that variable is set, creating the directory
if needed. A `validate_entry()` guard enforces the gate before writing:
single line, 1–240 characters, not blank, no leading/trailing whitespace,
no trailing newline.

```sh
python3 main.py
# writes /output/entry.txt (176 chars)
```

## Why the line works

It is a whole story in one sentence. Mara has a character and a history:
thirty years of keeping a light for a ship that never comes. The turn is
her choice — the night she finally lets the light go dark, giving up the
watch. And the ending lands by reversing the premise: the keeper who spent
her life guiding others home is, at last, the one being guided home, by the
harbour lights coming on one by one. Every word earns its place: cut
"thirty years" and there is no weight to the wait; cut "one by one" and the
ending loses its slow, answering warmth.
