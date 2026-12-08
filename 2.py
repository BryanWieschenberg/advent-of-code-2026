from pathlib import Path
from _template import get_day_input
from collections import defaultdict

input = get_day_input(Path(__file__).stem).strip()

pos = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
cts = defaultdict(int)

def sol(input: str):
    prev = "r"
    dist = 0
    for curr in input:
        cts[curr] += 1
        dist_local = (pos[curr] - pos[prev]) % 6
        dist += dist_local if dist_local else 6
        prev = curr
    return dist

# optimal order is r->v->b->g->y->o
res1 = sol(input)

res2 = ""

for c in ["r"] + list(pos.keys())[:0:-1]:
    res2 += c * cts[c]

print(res1, sol(res2))
