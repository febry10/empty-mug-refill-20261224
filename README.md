# Empty Mug, 3 PM: The Refill Text

![make.fun](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd.svg)
![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/febry10/empty-mug-refill-20261224/rank.svg)
![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd/febry10/empty-mug-refill-20261224/reward.svg)

make.fun entry for **"Empty Mug, 3 PM: The Refill Text"**
([bounty](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-the-refill-text-08ecb2fd)).

## The entry

One witty text message, sent by an empty desk coffee mug at 3 PM,
begging its owner for an afternoon refill:

> It's 3 PM and I'm so empty I can hear my own echo. Refill me — or I tell everyone about the 2 PM nap.

101 characters, well under the 159-character limit.

## Why this text

- **On subject, first person:** the mug speaks for itself, at 3 PM, asking for a refill.
- **One clear beat:** an empty mug so hollow it hears its own echo — a detail only a mug could offer.
- **The punch:** a gentle blackmail twist (the 2 PM nap) that lands as clean, everyday office humor a coworker could read over a shoulder.
- **Voice:** a little desperate, a little dramatic, and still exactly something a mug would text.

## How it works

`main.py` (Python 3.13, standard library only) writes the text to
`/output/entry.txt`. The module documents the entry contract in its
docstring (single line, under the 159-character limit), and
`write_entry()` checks that contract — single line, under
`MAX_ENTRY_CHARS` — before writing, so a bad edit fails loudly
instead of producing an invalid entry.

## License

MIT — see `LICENSE`.
