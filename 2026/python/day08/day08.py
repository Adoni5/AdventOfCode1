import re
from math import isqrt

test_input = """Seed: abcde
Password start: 60
Password length: 8"""

pat = re.compile(r"^Seed: (?P<seed>\w+)\nPassword start: (?P<start>\d+)\nPassword length: (?P<length>\d+)$")


def length_after(n, step):
    """Length of the string after `step` steps, for a seed of length n."""
    return n + step * (step + 1) // 2


def step_that_wrote(n, p):
    """The step N whose appended block contains 1-indexed position p (p > n).

    Smallest N with n + N(N+1)/2 >= p, i.e. N(N+1)/2 >= m where m = p - n.
    """
    m = p - n
    step = (isqrt(8 * m + 1) - 1) // 2  # largest N with N(N+1)/2 <= m
    if step * (step + 1) // 2 < m:
        step += 1
    return step


def letter_at(seed, p):
    """Letter at 1-indexed position p, without building the string.

    Step N appends positions N..2N-1 reversed, so position p in that block is a
    reflection of an earlier position. Keep reflecting until we land in the seed.
    """
    n = len(seed)
    while p > n:
        step = step_that_wrote(n, p)
        p = length_after(n, step - 1) + 2 * step - p
    return seed[p - 1]


if m := pat.match(test_input):
    seed = m.group("seed")
    start = int(m.group("start"))
    length = int(m.group("length"))

    print("".join(letter_at(seed, p) for p in range(start, start + length)))
