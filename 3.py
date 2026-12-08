from pathlib import Path
from _template import get_day_input

input = get_day_input(Path(__file__).stem).splitlines()

seen = set() # set of trees encountered (r/c pt)
sqs = 0

W, H = len(input), len(input[0])

for r in range(len(input)):
    for c in range(len(input[r])):
        if input[r][c] == '#':
            seen.add((r, c))
            r_offset = c_offset = 1
            while 0 <= r_offset < W and 0 <= c_offset < H:
                if (r-r_offset, c) in seen and (r, c-c_offset) in seen and (r-r_offset, c-c_offset) in seen:
                    sqs += 1
                r_offset += 1
                c_offset += 1

print(sqs)
