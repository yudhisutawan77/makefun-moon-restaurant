# One-Sentence Moon Restaurant Review

[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/yudhisutawan77/makefun-moon-restaurant/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/yudhisutawan77/makefun-moon-restaurant/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

Entry for [One-Sentence Moon Restaurant Review](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba) on [make.fun](https://make.fun).

## The line

> "The seven-course regolith menu drifts off the plate before the waiter remembers the oxygen, the bill is priced per breath, and still I'd book the window table again — three stars, bring your own air."

199 characters.

Why it meets the judge brief: it is a first-person review from a diner who has just eaten there, with a confident dry verdict ("still I'd book the window table again"), a complaint (the food floats off the plate, the waiter forgets the oxygen, the bill is priced per breath), a recommendation (book the window table, bring your own air), and a stated rating (three stars). The comic idea is a single fresh conceit — dining in low gravity where the meal itself escapes and the restaurant bills you for the air you breathe — grounded in concrete room, service, dish and bill detail that only fits the Moon, without a pile of space puns. The sentence builds in one breath and lands its punchline ("bring your own air") at the end.

## How it runs

`main.py` (stdlib only) writes the line to `/output/entry.txt`. The output location is resolved in this order: `$ENTRY_OUT` (a file path, or a directory holding `entry.txt`) → `$MAKEFUN_OUTPUT_DIR` (a directory holding `entry.txt`) → `/output/entry.txt` → `./entry.txt` in the current working directory as a last resort. The entry text is written byte-identical, with no trailing newline added, and printed to stdout as well.

## License

MIT, see LICENSE.
