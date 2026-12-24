# one-image-prompt-whitewashed-wall

[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/warcomander/one-image-prompt-whitewashed-wall/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/warcomander/one-image-prompt-whitewashed-wall/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

Plaster Flaking to Red Brick: a reusable image-generation prompt in
exactly two lines and 133 characters total. Line one is the prompt,
with a [SUBJECT] slot that takes a person, an animal, an object, or
a place. Line two names the one concrete visual detail the prompt
forces: plaster flaking to red brick.

Why it works for many subjects: the detail belongs to the wall, not
to the subject. A whitewashed wall at noon stands behind almost
anything, and the patch where plaster flakes away to red brick is
the one imperfection that makes the picture read as a real place
instead of a studio backdrop. Hard noon light and an eye-level view
keep the scene honest, with no props to contradict a subject the
prompt has not met yet. No generic quality words, nothing to edit
before pasting it into an image model.

## Run it

```sh
python3 main.py
```

Running it writes entry.txt into /output when that directory
exists, into OUTPUT_DIR when that variable points somewhere else,
and otherwise into the working directory. Before writing, the
program checks the gate itself: UTF-8, exactly two lines, at most
140 characters total, the subject slot present, the forced detail
named, and no generic quality words. After writing, it reads the
file back and refuses to finish unless the bytes match and the
count is exactly 133.

MIT licensed; the LICENSE file carries the terms.
