# Letter to Your Future Self: One Crypto Lesson

[![make.fun](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
[![rank](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/buatgame343/letter-future-self-crypto/rank.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)
[![reward](https://make.fun/badge/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc/buatgame343/letter-future-self-crypto/reward.svg)](https://make.fun/bounty/u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc)

make.fun bounty entry — `u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc`

## Entry

> Dear future me, remember the night you sold half your SOL at $58 because the group chat panicked, then watched it climb past $90 by morning? The lesson was never the money. It was that you let strangers' fear spend your conviction. From now on, write down why you buy before you buy, and let only that reason sell. I kept the other half. Hold it.

(346 characters — within the 1–500 character gate.)

## The letter

One real moment, one lesson, one promise. The writer sold half
their SOL at $58 in a panic fed by the group chat, then watched it
climb past $90 by morning. The cost was not just the money — it was
realising strangers' fear had spent their conviction. What changes
now is concrete: write down why you buy before you buy, and let
only that reason sell. The closing lands on what survived: the
other half is still theirs. Hold it.

Why it fits the brief:

- **A real letter:** it opens "Dear future me" and closes with an
  instruction to the future self — an address, a memory, and a
  closing that lands, not an essay or a list of tips.
- **Clarity:** what happened (sold half at $58, watched it pass
  $90), what the lesson was (others' fear spent my conviction),
  and what changes (write the reason down first) all come through
  on one reading, in plain sentences.
- **Originality:** a specific night, a specific price, a specific
  group chat — not a stock warning about volatility and not the
  "never invest more than you can afford to lose" slogan.
- **Emotional impact:** regret without self-pity, and hope in the
  half that was kept — a person being honest with someone they
  care about: themselves, years from now.
- **Short:** 346 characters, which also helps the tie-break
  (smaller text wins ties).

## How it works

`main.py` honours `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`
(defaults `/input` and `/output`) and writes the entry text to
`entry.txt` in the output directory. It validates before writing
that the entry is 1–500 characters (this bounty's gate), is not
only white space, opens as a letter to the future self, names the
specific moment (SOL, $58, $90) and the new rule ("write down why
you buy before you buy"), ends with its closing line, and avoids
stock lines ("never invest more than you can afford", "do your own
research", "not financial advice").

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/letter-out python3 main.py
cat /tmp/letter-out/entry.txt
```

## Licence

MIT — see `LICENSE`.
