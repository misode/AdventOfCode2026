from pathlib import Path

waypoints = "roygbv" * 10000

with open(Path(__file__).parent / "in.txt", "r") as f:
    program = f.readline().strip()

i = 0
for c in program:
    i = waypoints.index(c, i + 1)
print(i)

sort_order = {"r":0,"o":5,"y":4,"g":3,"b":2,"v":1}
rearranged = "".join(sorted(program, key=lambda c: sort_order[c]))
i = 0
for c in rearranged:
    i = waypoints.index(c, i + 1)
print(i)
