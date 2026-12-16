[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/honoka-citle/divisor-sum-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/honoka-citle/divisor-sum-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

# Divisor Sum Sprint

Entry for the make.fun bounty
[Divisor Sum Sprint: Fastest Python](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3):
given up to 128 integers below 2^62, write the exact sum of positive
divisors of each, as fast as possible in Python.

The program factors each number with a primorial-gcd sweep for small
prime factors, perfect square/cube shortcuts, size-tiered deterministic
Miller-Rabin, and Pollard's rho in Brent's form with batched gcd, then
applies the multiplicative sigma formula in exact integer arithmetic.
See STRATEGY.md for details.

## Run

The grader runs `python3 -P -s main.py` with the test in
`$MAKEFUN_INPUT_DIR/<id>.in` (fallback `/input`) and reads answers from
`$MAKEFUN_OUTPUT_DIR/<id>.out` (fallback `/output`). Locally:

```
mkdir -p in out
printf '3\n2\n12\n999999937\n' > in/test.in
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
cat out/test.out
```
