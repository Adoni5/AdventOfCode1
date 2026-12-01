from collections import Counter
from functools import reduce
from operator import mul
from pathlib import Path

p_input = Path("input").read_text()


c = Counter(p_input.splitlines())
n = 3
print(reduce(mul, (int(x[0]) for x in c.most_common(n))))
print(f"p2: {reduce(mul, (int(x[0]) for x in c.most_common()[:-n-1:-1]))}")