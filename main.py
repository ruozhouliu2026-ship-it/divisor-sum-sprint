#!/usr/bin/env python3
"""Divisor Sum Sprint entry.

For each X (up to 128 values, each below 2^62) print sigma(X), the sum
of its divisors. The route: trial-divide by the first twelve primes,
then split what remains with deterministic Miller-Rabin (exact below
2^64) plus Pollard's rho with batched gcd. Sigma is multiplicative, so
once the prime factorisation is known the answer is a product over
prime powers. Repeated inputs are answered from a cache.
"""
import sys
from math import gcd
from random import Random

# Deterministic Miller-Rabin bases, exact for n < 2^64.
_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)
_SMALL = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
_rng = Random(0x5EED)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in _SMALL:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in _BASES:
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _pollard(n: int) -> int:
    if n % 2 == 0:
        return 2
    if n % 3 == 0:
        return 3
    while True:
        c = _rng.randrange(1, n)
        x = _rng.randrange(0, n)
        y, r, q, g = x, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(128, r - k)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                k += 128
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


def _factor(n: int, out: dict) -> None:
    if n == 1:
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + 1
        return
    d = _pollard(n)
    _factor(d, out)
    _factor(n // d, out)


def sigma(x: int) -> int:
    if x <= 1:
        return x  # sigma(0) = 0 by convention here; sigma(1) = 1
    factors = {}
    n = x
    for p in _SMALL:
        if p * p > n:
            break
        while n % p == 0:
            factors[p] = factors.get(p, 0) + 1
            n //= p
    if n > 1:
        _factor(n, factors)
    total = 1
    for p, e in factors.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def solve(data: bytes) -> str:
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    # First value is N when it matches the remaining count; otherwise treat
    # every value as a case (defensive against header-less variants).
    cases = nums[1:1 + nums[0]] if len(nums) - 1 >= nums[0] else nums
    cache = {}
    out = []
    for x in cases:  # the same X may appear more than once
        if x not in cache:
            cache[x] = sigma(x)
        out.append(str(cache[x]))
    return "\n".join(out) + "\n"


def main() -> None:
    # Grading reads /input/<id>.in and writes /output/<id>.out (stdin is
    # closed); grade-local passes the directories by environment. Check
    # the input directory first so a file-mode run never blocks on stdin.
    import os

    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or (
        "/input" if os.path.isdir("/input") else None
    )
    files = []
    if in_dir and os.path.isdir(in_dir):
        files = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    if files:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(out_dir, exist_ok=True)
        for name in files:
            with open(os.path.join(in_dir, name), "rb") as fh:
                result = solve(fh.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(result)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
