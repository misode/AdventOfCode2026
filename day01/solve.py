from collections import Counter
from pathlib import Path

with open(Path(__file__).parent / "in.txt", "r") as f:
    nums = [int(l.strip()) for l in f]

ids = [e[0] for e in Counter(nums).most_common()]

print(ids[0] * ids[1] * ids[2])
print(ids[-3] * ids[-2] * ids[-1])
