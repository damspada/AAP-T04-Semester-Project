# Exercise 3 - Procedural Generation: Recursive Patterns
# random.seed is fixed in the tests, so every run gives the same terrain.
# The offset is halved at each level, like the segments (or the squares), so the small details move less.

import random


# PART 1 - MIDPOINT DISPLACEMENT ON A LINE
# returns the new points between the two ends, from left to right (the two ends are not in the list)

def midpoint_displacement(x1, y1, x2, y2, roughness, depth):
    if depth == 0:
        return []
    mid_x = (x1 + x2) / 2
    mid_y = (y1 + y2) / 2 + roughness * random.uniform(-1, 1)
    left = midpoint_displacement(x1, y1, mid_x, mid_y, roughness / 2, depth - 1)
    right = midpoint_displacement(mid_x, mid_y, x2, y2, roughness / 2, depth - 1)
    return left + [(mid_x, mid_y)] + right


def make_line(x1, y1, x2, y2, roughness, depth):
    # the whole line with its two ends
    return [(x1, y1)] + midpoint_displacement(x1, y1, x2, y2, roughness, depth) + [(x2, y2)]


# PART 2 - TERRAIN WITH THE DIAMOND-SQUARE ALGORITHM
# the grid has 2^depth + 1 points on each side, then we keep only height x width

def generate_terrain(width, height, roughness, depth):
    size = 2 ** depth + 1
    grid = []
    for row in range(size):
        grid.append([0.0] * size)
    # the 4 corners stay at height 0
    diamond_square(grid, size - 1, roughness)
    terrain = []
    for row in range(min(height, size)):
        terrain.append(grid[row][:min(width, size)])
    return terrain


def diamond_square(grid, step, roughness):
    if step < 2:
        return
    half = step // 2
    n = len(grid)
    # diamond step: the center of each square = average of its 4 corners + offset
    for row in range(half, n, step):
        for col in range(half, n, step):
            total = grid[row - half][col - half] + grid[row - half][col + half]
            total = total + grid[row + half][col - half] + grid[row + half][col + half]
            grid[row][col] = total / 4 + roughness * random.uniform(-1, 1)
    # square step: the middle of each side = average of its neighbours (3 on the border) + offset
    for row in range(0, n, half):
        start = half
        if row % step != 0:
            start = 0
        for col in range(start, n, step):
            total = 0
            count = 0
            for dr, dc in [(-half, 0), (half, 0), (0, -half), (0, half)]:
                r = row + dr
                c = col + dc
                if 0 <= r < n and 0 <= c < n:
                    total = total + grid[r][c]
                    count = count + 1
            grid[row][col] = total / count + roughness * random.uniform(-1, 1)
    # the same on squares 2 times smaller, with 2 times less roughness
    diamond_square(grid, half, roughness / 2)


# PART 3 - ARTIFACTS
# a cell is suspicious if its height changes more than threshold with the cell on its right or below

def detect_artifacts(terrain_grid, threshold):
    suspicious = []
    rows = len(terrain_grid)
    for row in range(rows):
        cols = len(terrain_grid[row])
        for col in range(cols):
            h = terrain_grid[row][col]
            bad = False
            if col + 1 < cols and abs(terrain_grid[row][col + 1] - h) > threshold:
                bad = True
            if row + 1 < rows and abs(terrain_grid[row + 1][col] - h) > threshold:
                bad = True
            if bad:
                suspicious.append((row, col))
    return suspicious


def max_height(grid):
    best = 0
    for row in grid:
        for h in row:
            if abs(h) > best:
                best = abs(h)
    return best


def check(name, result, expected):
    if result == expected:
        print("OK", name, "->", result)
    else:
        print("FAIL", name, "->", result, "but expected", expected)


def run_tests():
    random.seed(7)
    print("Midpoint displacement")
    check("depth 1: one midpoint", len(midpoint_displacement(0, 0, 8, 0, 1, 1)), 1)
    check("1024-pixel line, depth 10: 2^10 - 1 midpoints", len(midpoint_displacement(0, 0, 1024, 0, 50, 10)), 1023)
    line = make_line(0, 0, 1024, 0, 50, 10)
    xs = []
    for p in line:
        xs.append(p[0])
    check("x of the points from 0 to 1024 in order, step 1", xs == list(range(0, 1025)), True)
    flat = make_line(0, 10, 16, 30, 0, 4)
    straight = True
    for x, y in flat:
        if abs(y - (10 + 20 * x / 16)) > 1e-9:
            straight = False
    check("roughness 0: the points stay on the straight line", straight, True)
    rough = make_line(0, 0, 1024, 0, 2, 10)
    highest = 0
    for x, y in rough:
        highest = max(highest, abs(y))
    check("roughness 2: the line never goes higher than 2 + 1 + 0.5 + ... < 4", highest < 4, True)
    check("depth 0: no midpoint", midpoint_displacement(0, 0, 8, 8, 1, 0), [])

    print("\nTerrain (diamond-square)")
    t = generate_terrain(9, 9, 1, 3)
    check("depth 3: 9 x 9 heights", (len(t), len(t[0])), (9, 9))
    check("the 4 corners stay at 0", (t[0][0], t[0][8], t[8][0], t[8][8]), (0.0, 0.0, 0.0, 0.0))
    t = generate_terrain(5, 3, 1, 3)
    check("cut to width 5 and height 3", (len(t), len(t[0])), (3, 5))
    check("roughness 0: everything at 0", max_height(generate_terrain(17, 17, 0, 4)), 0)
    t = generate_terrain(17, 17, 1, 4)
    check("roughness 1: heights not 0 and smaller than 2", 0 < max_height(t) < 2, True)
    check("depth 0: only the corners", generate_terrain(1, 1, 1, 0), [[0.0]])

    print("\nArtifacts")
    smooth = generate_terrain(33, 33, 1, 5)
    check("natural terrain: no jump bigger than 2", detect_artifacts(smooth, 2), [])
    smooth[10][10] = 50
    found = detect_artifacts(smooth, 2)
    check("one spike at (10, 10) is found with its neighbours", sorted(found), [(9, 10), (10, 9), (10, 10)])
    wall = []
    for row in range(4):
        wall.append([0, 0, 9, 9])
    check("a straight cliff gives a vertical line of cells", detect_artifacts(wall, 5), [(0, 1), (1, 1), (2, 1), (3, 1)])
    check("empty grid", detect_artifacts([], 1), [])


if __name__ == "__main__":
    run_tests()
