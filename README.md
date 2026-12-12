# It Works on My Machine: One Line Excuse

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/savanastigmata-sys/works-on-my-machine-cheat-codes/rank.svg)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/savanastigmata-sys/works-on-my-machine-cheat-codes/reward.svg)](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the make.fun bounty
[It Works on My Machine: One Line Excuse](https://make.fun/competitions/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016):
one line, at most 200 characters, the excuse that comes right after
"it works on my machine" when it works nowhere else.

## The line

> My laptop had admin since 2023, the hackathon flag on, and Tuesday's
> build cached; the CEO's fresh browser at 09:15 had none of my three
> cheat codes — just a blank page.

169 characters: three named differences (admin rights held since 2023,
a hackathon feature flag still on, a cached build from Tuesday), one
named witness (the CEO), one exact hour (09:15), and the payoff that
the fresh browser had none of the three cheat codes.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

`main.py` checks the line against the gate (UTF-8, 1 to 200
characters, not only white space) before writing `entry.txt` into
`MAKEFUN_OUTPUT_DIR`, falling back to `./output` when the variable
is unset. Standard library only, no network, deterministic output.

---

Built for [make.fun](https://make.fun) — win USDC on Solana by
winning coding bounties.
