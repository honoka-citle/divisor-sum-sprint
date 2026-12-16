import os
from math import gcd, isqrt


def _primes_below(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            step = i
            start = i * i
            sieve[start:limit:step] = b"\x00" * ((limit - 1 - start) // step + 1)
    return [i for i, v in enumerate(sieve) if v]


SMALL_PRIMES = _primes_below(1000)


def _primorial(primes):
    level = list(primes)
    while len(level) > 1:
        level = [level[i] * level[i + 1] if i + 1 < len(level) else level[i]
                 for i in range(0, len(level), 2)]
    return level[0]


# One gcd against this product finds every prime factor below 1000,
# far cheaper than a Python trial-division loop over 168 primes.
PRIMORIAL = _primorial(SMALL_PRIMES)

# Deterministic Miller-Rabin base sets by size.  The last set (Sinclair's)
# decides every n < 2**64; the smaller tiers use the known strong
# pseudoprime bounds for the first prime bases.
_MR_TIERS = (
    (2047, (2,)),
    (1373653, (2, 3)),
    (25326001, (2, 3, 5)),
    (3215031751, (2, 3, 5, 7)),
    (2152302898747, (2, 3, 5, 7, 11)),
    (3474749660383, (2, 3, 5, 7, 11, 13)),
    (341550071728321, (2, 3, 5, 7, 11, 13, 17)),
    (3825123056546413051, (2, 3, 5, 7, 11, 13, 17, 19, 23)),
)
_MR_BIG = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    # Callers guarantee n has no prime factor below 1000 (the primorial
    # gcd in sigma stripped them, and factors of such an n inherit that),
    # so no trial division is needed here.
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    bases = _MR_BIG
    for bound, tier in _MR_TIERS:
        if n < bound:
            bases = tier
            break
    nm1 = n - 1
    for a in bases:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == nm1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == nm1:
                break
        else:
            return False
    return True


def _rho(n):
    """Pollard's rho with Brent's cycle search; returns a nontrivial factor."""
    if n % 2 == 0:
        return 2
    # Derive the first polynomial constant from n so numbers planted to
    # defeat x^2 + 1 from 2 do not waste a full cycle; retry with the
    # next constant whenever a cycle closes without a factor.
    c = 1 + ((n >> 32) ^ n) % 97
    while True:
        y = 2
        r = 1
        g = 1
        x = ys = 0
        while g == 1:
            x = y
            i = r
            while i >= 4:
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                y = (y * y + c) % n
                i -= 4
            while i:
                y = (y * y + c) % n
                i -= 1
            k = 0
            while k < r and g == 1:
                ys = y
                take = r - k
                if take > 128:
                    take = 128
                q = 1
                i = take
                while i >= 4:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    i -= 4
                while i:
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                    i -= 1
                g = gcd(q, n)
                k += take
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1


def _factor_into(n, mult, out):
    if n == 1:
        return
    r = isqrt(n)
    if r * r == n:
        _factor_into(r, mult * 2, out)
        return
    if is_prime(n):
        out[n] = out.get(n, 0) + mult
        return
    # Cube check: float cube root is only a guess, verified exactly.
    t = round(n ** (1.0 / 3.0))
    for cand in (t - 1, t, t + 1):
        if cand > 1 and cand * cand * cand == n:
            _factor_into(cand, mult * 3, out)
            return
    d = _rho(n)
    _factor_into(d, mult, out)
    _factor_into(n // d, mult, out)


def sigma(n):
    if n == 1:
        return 1
    factors = {}
    m = n
    g = gcd(m, PRIMORIAL)
    if g > 1:
        for p in SMALL_PRIMES:
            if g == 1:
                break
            if g % p == 0:
                e = 0
                while m % p == 0:
                    m //= p
                    e += 1
                factors[p] = e
                g //= p
    if m > 1:
        _factor_into(m, 1, factors)
    result = 1
    for p, e in factors.items():
        if e == 1:
            result *= p + 1
        else:
            result *= (p ** (e + 1) - 1) // (p - 1)
    return result


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read().split()
    count = int(data[0])
    cache = {}
    lines = []
    for token in data[1:1 + count]:
        x = int(token)
        ans = cache.get(x)
        if ans is None:
            ans = sigma(x)
            cache[x] = ans
        lines.append(str(ans))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(lines))
        fh.write("\n")


if __name__ == "__main__":
    main()
