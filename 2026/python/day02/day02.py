with open("2026/python/day02/input") as f:
    program = f.read()

sequence = "roygbv"

def distance(program):
    colour_pos = {c: i for (i, c) in enumerate(sequence, start=1)}
    cursor = 1
    dist = 0
    for waypoint in program:
        new_cursor = colour_pos[waypoint]
        if new_cursor <= cursor:
            travelled = len(sequence) - abs(new_cursor - cursor)
        else:
            travelled = new_cursor - cursor
        dist += travelled
        cursor = new_cursor
    return dist

print(distance(program=program))
## part 2
from collections import Counter, deque
import copy
positions = Counter(program)

cursor = sequence[0]
dist = 0
new_prog = []
p_rotate = deque(sequence)
max_dists = {sequence[0]: [sequence[0], *sequence[1:][::-1]]}
for col in sequence[1:]:
    p_rotate.rotate(-1)
    slice_me = list(copy.deepcopy(p_rotate))
    max_dists[col] = [slice_me[0], *list(reversed(slice_me[1:]))]
while 1:
    if not positions.total():
        break
    for best_waypoint in max_dists[cursor]:
        if positions[best_waypoint]:
            new_prog.append(best_waypoint)
            cursor = best_waypoint
            positions[best_waypoint] -= 1
            break
print(distance("".join(new_prog)))
