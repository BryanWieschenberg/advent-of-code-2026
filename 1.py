from pathlib import Path
from _template import get_day_input
from collections import defaultdict

input = get_day_input(Path(__file__).stem)

cts = defaultdict(int) # {id: ct}

for v in input:
    if not v.strip():
        continue
    cts[v] += 1

sorted_ids = list(map(int, sorted(cts, key=lambda v: cts[v])))
top_3 = sorted_ids[-3:]

for id in sorted_ids[-2:]:
    top_3 *= id

bottom_3 = sorted_ids[:3]

for id in sorted_ids[-2:]:
    top_3 *= id

print(top_3, bottom_3)
