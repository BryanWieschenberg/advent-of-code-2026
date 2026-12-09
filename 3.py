from pathlib import Path
from _template import get_day_input

input = get_day_input(Path(__file__).stem).splitlines()

seen = set() # set of trees encountered (r/c pt)
sqs = sqs_rot = 0

W, H = len(input), len(input[0])

for r in range(W):
    for c in range(H):
        if input[r][c] == '#':
            seen.add((r, c))

for r in range(1, W):
    for c in range(1, H):
        if (r, c) in seen:
            offset = 1
            while 0 <= r-offset < W and 0 <= c-offset < H:
                if (r-offset, c) in seen and (r, c-offset) in seen and (r-offset, c-offset) in seen:
                    sqs += 1
                offset += 1

for r in range(1, W):
    for c in range(1, H):
        offset = 1
        while 0 <= r-offset < W and 0 <= c-offset < H:
            rot = 0
            while rot < offset:
                r1, c1, r2, c2 = r, c, r-offset, c-offset # base coords before
                if (
                    (r1, c1-rot) in seen and
                    (r1-rot, c2) in seen and
                    (r2+rot, c1) in seen and
                    (r2, c2+rot) in seen
                ):
                    sqs_rot += 1
                rot += 1
            offset += 1

print(sqs, sqs_rot)
