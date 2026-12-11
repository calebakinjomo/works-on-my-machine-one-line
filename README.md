# It Works on My Machine: One Line Excuse

[![competition](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/calebakinjomo/works-on-my-machine-one-line/rank.svg)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/calebakinjomo/works-on-my-machine-one-line/reward.svg)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

An entry for the [make.fun bounty "It Works on My Machine: One Line Excuse"](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016).

## The entry

> ...because the intern clicked the deploy button twice at 4:58 p.m. and the second click overwrote the first one while the whole team watched.

138 characters, one line, no trailing newline. The sentence that comes right
after "it works on my machine" — when it very clearly does not work anywhere else.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` is deterministic: no network, no randomness, no clock reads. Every run
writes the exact same 138 characters to `/output/entry.txt`.

## Why this line

Eight candidates were drafted and scored against the five judge criteria
(a real excuse; humour in one read; the exact culprit; the exact hour or
witness; relatable). The shortlist:

| # | Line (short) | Verdict |
|---|--------------|---------|
| A | staging cache serving Tuesday's build, client watching at 3 p.m. (129) | Strong, but a stale cache is a familiar joke |
| B | laptop clock said 2 a.m., server thought it was yesterday (136) | Funny, but no witness named |
| C | undocumented env var only exists on my laptop (130) | Specific, but the var itself is unnamed |
| **D** | **intern clicked deploy twice at 4:58 p.m., whole team watched (138)** | **Winner** |
| E | .env password the repo never got (137) | Good, but no hour named |
| F | build only passes when the VPN is on (137) | Culprit is vague, no hour |
| G | test user from March that never existed anywhere else (152) | Good, but no hour named |
| H | cache remembered the old password, broke at 9 a.m. (141) | Solid, "the whole thing broke" is generic |

D wins because it is the only candidate that nails all five criteria at once:
the exact culprit (a double-clicked deploy), the exact minute (4:58 p.m. —
two minutes before home time, when everyone is watching the clock), the
exact witness (the whole team), and the most instantly funny image of the
bunch — a human mistake, not a config file. Everybody has watched a deploy
die in front of a room full of people.

## License

MIT — see [LICENSE](LICENSE).
