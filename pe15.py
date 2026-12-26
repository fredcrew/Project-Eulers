from functools import cache

GRID_SIZE = 20

@cache
def count_paths(i, j):
    # Base case: on the boundary, only 1 straight path remains
    if i == GRID_SIZE or j == GRID_SIZE:
        return 1
    # Move right + move down
    return count_paths(i + 1, j) + count_paths(i, j + 1)

print(count_paths(0, 0))