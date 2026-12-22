# Exercise 1 - Divide & Conquer: Spatial Splitting
# A region is a tuple (x, y, width, height): (x, y) is the top-left corner.
# A point (px, py) is inside if x <= px < x + width and y <= py < y + height,
# so a point on the border of two quadrants is counted only one time.

import random

# the space of the example: 100 x 100
SPACE = (0, 0, 100, 100)


# PART 1 - SPLIT A REGION
# returns the regions where the recursion stops (the leaves)

def split_region(x, y, width, height, min_size):
    if width < min_size or height < min_size:
        return [(x, y, width, height)]
    w = width / 2
    h = height / 2
    leaves = []
    # top-left, top-right, bottom-left, bottom-right
    leaves = leaves + split_region(x, y, w, h, min_size)
    leaves = leaves + split_region(x + w, y, w, h, min_size)
    leaves = leaves + split_region(x, y + h, w, h, min_size)
    leaves = leaves + split_region(x + w, y + h, w, h, min_size)
    return leaves


def quadrants(region):
    x, y, width, height = region
    w = width / 2
    h = height / 2
    return [(x, y, w, h), (x + w, y, w, h), (x, y + h, w, h), (x + w, y + h, w, h)]


# PART 2 - COUNT THE POINTS

def is_inside(point, region):
    x, y, width, height = region
    px, py = point
    return x <= px < x + width and y <= py < y + height


def count_points_in_region(points, region):
    count = 0
    for p in points:
        if is_inside(p, region):
            count = count + 1
    return count


def random_points(n, seed):
    random.seed(seed)
    points = []
    for i in range(n):
        points.append((random.uniform(0, 100), random.uniform(0, 100)))
    return points


# PART 3 - DENSE REGIONS
# density = points / area; only the leaves with density > threshold are returned

def find_dense_regions(points, min_size, density_threshold):
    dense = []
    search_dense(points, SPACE, min_size, density_threshold, dense)
    return dense


def search_dense(points, region, min_size, density_threshold, dense):
    # points contains only the points inside region
    if len(points) == 0:
        # no point here: no dense region inside, we stop early
        return
    x, y, width, height = region
    if width < min_size or height < min_size:
        if len(points) / (width * height) > density_threshold:
            dense.append(region)
        return
    for q in quadrants(region):
        # each quadrant receives only its own points, so we never read all the points again
        inside = []
        for p in points:
            if is_inside(p, q):
                inside.append(p)
        search_dense(inside, q, min_size, density_threshold, dense)


def count_calls(points, region, min_size):
    # number of calls of search_dense (with threshold 0, nothing is cut by the density)
    if len(points) == 0:
        return 1
    x, y, width, height = region
    if width < min_size or height < min_size:
        return 1
    calls = 1
    for q in quadrants(region):
        inside = []
        for p in points:
            if is_inside(p, q):
                inside.append(p)
        calls = calls + count_calls(inside, q, min_size)
    return calls


def check(name, result, expected):
    if result == expected:
        print("OK", name, "->", result)
    else:
        print("FAIL", name, "->", result, "but expected", expected)


def run_tests():
    print("Split")
    check("100 x 100, min 10: 4^4 = 256 leaves", len(split_region(0, 0, 100, 100, 10)), 256)
    check("leaves of 100 x 100, min 10: 6.25 x 6.25", split_region(0, 0, 100, 100, 10)[0], (0, 0, 6.25, 6.25))
    check("already smaller than min_size: no split", split_region(0, 0, 5, 5, 10), [(0, 0, 5, 5)])
    leaves = split_region(0, 0, 64, 64, 2)
    total = 0
    for r in leaves:
        total = total + r[2] * r[3]
    check("64 x 64 until 1 x 1: 4096 leaves, same total area", (len(leaves), total), (4096, 4096))

    print("\nCount points")
    points = random_points(100, 1)
    check("all the points in the whole space", count_points_in_region(points, SPACE), 100)
    total = 0
    for q in quadrants(SPACE):
        total = total + count_points_in_region(points, q)
    check("the 4 quadrants of level 1 sum to 100", total, 100)
    border = [(50, 50), (0, 0), (100, 100)]
    counts = []
    for q in quadrants(SPACE):
        counts.append(count_points_in_region(border, q))
    check("(50, 50) only in the bottom-right quadrant, (100, 100) outside", counts, [1, 0, 0, 1])
    check("no points", count_points_in_region([], SPACE), 0)

    print("\nDense regions")
    cluster = []
    random.seed(2)
    for i in range(80):
        cluster.append((random.uniform(0, 12), random.uniform(0, 12)))
    mixed = cluster + random_points(20, 3)
    dense = find_dense_regions(mixed, 10, 0.5)
    corner = True
    for x, y, w, h in dense:
        if x >= 12.5 or y >= 12.5:
            corner = False
    check("the dense regions are all in the cluster of the top-left corner", (len(dense) > 0, corner), (True, True))
    check("uniform points: no region with density > 0.5", find_dense_regions(random_points(100, 4), 10, 0.5), [])
    check("no points: no dense region", find_dense_regions([], 10, 0), [])
    one = find_dense_regions([(99, 99)], 10, 0)
    check("one point: one leaf, in the bottom-right corner", one, [(93.75, 93.75, 6.25, 6.25)])

    print("\nNumber of calls (question 2)")
    spread = random_points(100, 5)
    clustered = []
    for i in range(100):
        clustered.append((random.uniform(0, 3), random.uniform(0, 3)))
    print("  100 points spread:", count_calls(spread, SPACE, 1), "calls")
    print("  100 points in one corner:", count_calls(clustered, SPACE, 1), "calls")
    check("all points in a corner: much less calls", count_calls(clustered, SPACE, 1) < count_calls(spread, SPACE, 1), True)
    check("without points the recursion stops at once", count_calls([], SPACE, 1), 1)


if __name__ == "__main__":
    run_tests()
