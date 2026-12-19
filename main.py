import os
from functools import cache
from math import gcd, isqrt


def prime(n):
    d = n - 1
    while d % 2 == 0:
        d //= 2
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x == 1:
            continue
        k = d
        while x != n - 1:
            k *= 2
            if k == n - 1:
                return False
            x = x * x % n
    return True


def factor(n):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if n % p == 0:
            return p
    r = isqrt(n)
    if r * r == n:
        return factor(r)
    if prime(n):
        return n
    c = 0
    while True:
        c += 1
        y = 2
        length = 1
        g = 1
        while g == 1:
            x = y
            for _ in range(length):
                y = (y * y + c) % n
            for i in range(0, length, 64):
                q = 1
                for _ in range(min(64, length - i)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                if g > 1:
                    break
            length *= 2
        if g < n:
            return factor(g)


@cache
def sigma(n):
    result = 1
    while n > 1:
        p = factor(n)
        term = 1
        while n % p == 0:
            n //= p
            term = term * p + 1
        result *= term
    return str(result)


src = os.getenv('MAKEFUN_INPUT_DIR', '/input')
dst = os.getenv('MAKEFUN_OUTPUT_DIR', '/output')
for name in os.listdir(src):
    if name.endswith('.in'):
        with open(os.path.join(src, name)) as f:
            next(f)
            answers = [sigma(int(line)) for line in f]
        with open(os.path.join(dst, name[:-3] + '.out'), 'w', newline='\n') as f:
            print(*answers, sep='\n', file=f)
