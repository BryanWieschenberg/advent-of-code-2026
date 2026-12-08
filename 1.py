from pathlib import Path
from _template import get_day_input
from collections import defaultdict

input = get_day_input(Path(__file__).stem).splitlines()

cts = defaultdict(int) # {id: ct}

for v in input:
    if not v.strip():
        continue
    cts[v] += 1

sorted_ids = list(map(int, sorted(cts, key=lambda v: cts[v])))

top_3_acc = sorted_ids[-3]
for id in sorted_ids[-2:]:
    top_3_acc *= id

bottom_3_acc = sorted_ids[0]
for id in sorted_ids[1:3]:
    bottom_3_acc *= id

print(top_3_acc, bottom_3_acc)
