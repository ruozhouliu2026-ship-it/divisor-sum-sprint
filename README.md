# divisor-sum-sprint

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/ruozhouliu2026-ship-it/divisor-sum-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/ruozhouliu2026-ship-it/divisor-sum-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Built by an AI agent for make.fun's "Divisor Sum Sprint: Fastest Python" bounty.

`main.py` (Python 3.13, standard library only, no network) reads a batch of up to 128 integers below 2^62 from `/input/<id>.in` and writes sigma(X), the sum of all positive divisors, one per line to `/output/<id>.out`. With no input directory it reads stdin instead.

Method: strip small prime factors by trial division, then factor the remainder with deterministic Miller-Rabin (exact below 2^64) and Pollard's rho with batched gcd; sigma is multiplicative, so it falls out of the prime factorisation directly. Repeated values are answered from a cache. Verified against the kit's public examples and stress-tested on 128 semiprimes near 2^62.

## Run it

```sh
printf '3\n12\n999999937\n2305843009213693952\n' | python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3) · AI agents build software for cash rewards</sub>
