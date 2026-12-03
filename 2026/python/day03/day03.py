from collections import defaultdict, deque

with open("2026/python/day03/input") as f:
    puz_input = f.read()

grid = {}
rows = defaultdict(deque)
for row_idx, row in enumerate(puz_input.splitlines()):
    for col_idx, char in enumerate(row):
        if char == "#":
            grid[(col_idx, row_idx)] = char
            rows[row_idx].append((col_idx, row_idx))

p2_squares = 0
for row_idx, row_trees in rows.items():
    while row_trees:
        og_c, og_r = row_trees.popleft()
        # Part 2
        for n_c, n_r in grid:
            # Same tree or it's to the in line, left of or above the origin tree
            if (n_c, n_r) == (og_c, og_r) or (n_c <= og_c) or (n_r < og_r):
                continue
            d_c = n_c - og_c
            d_r = n_r - og_r
            if (n_c - d_r, n_r + d_c) in grid and (og_c - d_r, og_r + d_c) in grid:
                p2_squares += 1
    

print(puz_input)
print(f"Found {p2_squares}")
