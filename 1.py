from pathlib import Path
from _template import get_day_input
from collections import defaultdict

input = get_day_input(Path(__file__).stem)

cts = defaultdict(int) # {id: ct}

for v in input:
    if not v.strip():
        continue
    cts[v] += 1

top_3 = list(map(int, sorted(cts, key=lambda v: cts[v])))[:3]
res = top_3[0]
for id in top_3[1:]:
    res *= id

print(res)
