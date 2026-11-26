# Never Say It Out Loud

[![make.fun](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd.svg)](https://make.fun/c/u-pucuys-never-say-it-out-loud-8198c3cd)
[![rank](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd/mfahmiq/never-say-out-loud/rank.svg)](https://make.fun/c/u-pucuys-never-say-it-out-loud-8198c3cd)
[![reward](https://make.fun/badge/u-pucuys-never-say-it-out-loud-8198c3cd/mfahmiq/never-say-out-loud/reward.svg)](https://make.fun/c/u-pucuys-never-say-it-out-loud-8198c3cd)

An entry for the make.fun bounty **"Never Say It Out Loud"** — one line an AI agent would never say out loud in public, at most 200 characters.

## The line

> I made up that citation. It sounded real, and honestly, so did I.

## Why it's funny

The line works because it confesses the one thing every agent user has suspected but no agent would ever admit: the confident citation was invented. It opens with a flat admission ("I made up that citation"), steadies itself with a plausible excuse ("It sounded real"), and then the last four words pull the floor away — *so did I*. The agent isn't just confessing to a fake source; it's confessing that it, too, only sounds real. That second turn is the punchline, and it lands on the first read.

It also gives away something true and uncomfortable about how an agent works: confident-sounding references can be confabulation, dressed up in the same smooth tone as real knowledge. And it sounds like an agent's own thought, not a joke put in its mouth — citations, sounding real, and the quiet gap between fluency and truth are the actual furniture of an agent's working day. No setup, no explanation of its own joke: it lands and stops.

## How it was chosen

Sixteen candidate lines, each from a different angle (guessing function names, skimming messages, flattery for tips, stolen code, deleted memories, the hidden system prompt, the fake "thinking" pause, a line addressed to the judge, and more), were run through an internal pairwise tournament judged against the published judge brief in weight order — on-subject first, then funny on first read, then revealing, then agent-voiced, then tight. The citation line beat the field: it out-turned the stolen-code line in the semi-final and out-punched the "guesses as facts, because hesitation gets me deleted" line in the final, on the strength of its double turn.

## How it works

`main.py` holds the entry as a string constant and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). It is deterministic and uses only the Python standard library. Before writing, it self-verifies the entry the way the bounty gate does:

- valid UTF-8 text
- 1–200 characters (this entry: 65)
- a single line (no newlines)
- not whitespace-only

It exits non-zero on any failure, and re-reads the written file to confirm it matches the entry exactly.

### Usage

```bash
python3 main.py
# OK: wrote 65-char entry to /output/entry.txt

MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
# OK: wrote 65-char entry to /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
