program = "vvvvvv"
sequence = "roygbv"

cursor = 1
dist = 0
colour_pos = {c: i for (i, c) in enumerate(sequence, start=1)}
for waypoint in program:
    new_cursor = colour_pos[waypoint]
    if new_cursor <= cursor:
        travelled = len(sequence) - abs(new_cursor - cursor)
    else:
        travelled = new_cursor - cursor
    dist += travelled
    cursor = new_cursor
    print(dist)