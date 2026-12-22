# Exercise 2 - Fractal Drawing: Recursive Shapes
# The canvas is a grid of pixels: canvas[row][col] is 1 if the pixel is drawn, 0 otherwise.
# x is the column and y is the row, so y grows going down (like in an image).

import math


def new_canvas(width, height):
    canvas = []
    for row in range(height):
        canvas.append([0] * width)
    return canvas


def draw_pixel(canvas, x, y):
    # pixels outside the canvas are ignored
    if 0 <= y < len(canvas) and 0 <= x < len(canvas[0]):
        canvas[y][x] = 1


def draw_line(canvas, x1, y1, x2, y2):
    # one pixel for each step along the longest side of the line
    steps = max(abs(x2 - x1), abs(y2 - y1))
    steps = max(int(round(steps)), 1)
    for i in range(steps + 1):
        t = i / steps
        x = x1 + t * (x2 - x1)
        y = y1 + t * (y2 - y1)
        draw_pixel(canvas, int(round(x)), int(round(y)))


def draw_triangle(canvas, x, y, size):
    # (x, y) is the top-left corner of the square that contains the triangle
    top_x = x + size / 2
    draw_line(canvas, top_x, y, x, y + size)
    draw_line(canvas, x, y + size, x + size, y + size)
    draw_line(canvas, x + size, y + size, top_x, y)


# PART 1 - SIERPINSKI TRIANGLE
# returns the number of small triangles drawn

def draw_sierpinski(canvas, x, y, size, depth):
    if depth == 0:
        draw_triangle(canvas, x, y, size)
        return 1
    half = size / 2
    # top one, then bottom-left and bottom-right
    count = draw_sierpinski(canvas, x + half / 2, y, half, depth - 1)
    count = count + draw_sierpinski(canvas, x, y + half, half, depth - 1)
    count = count + draw_sierpinski(canvas, x + half, y + half, half, depth - 1)
    return count


# PART 2 - FRACTAL TREE
# angle in degrees: 90 goes up; each branch is 0.7 times shorter than its parent
# returns the number of lines drawn

def draw_tree(canvas, x, y, length, angle, depth):
    rad = math.radians(angle)
    end_x = x + length * math.cos(rad)
    # minus: on the canvas y grows going down
    end_y = y - length * math.sin(rad)
    draw_line(canvas, x, y, end_x, end_y)
    if depth == 0:
        return 1
    count = 1
    count = count + draw_tree(canvas, end_x, end_y, length * 0.7, angle + 30, depth - 1)
    count = count + draw_tree(canvas, end_x, end_y, length * 0.7, angle - 30, depth - 1)
    return count


# PART 3 - FRACTAL DIMENSION (BOX COUNTING)

def count_boxes(image, box_size):
    # number of boxes of box_size x box_size that contain at least one pixel drawn
    count = 0
    height = len(image)
    width = len(image[0])
    for top in range(0, height, box_size):
        for left in range(0, width, box_size):
            found = False
            row = top
            while not found and row < min(top + box_size, height):
                col = left
                while not found and col < min(left + box_size, width):
                    if image[row][col] == 1:
                        found = True
                    col = col + 1
                row = row + 1
            if found:
                count = count + 1
    return count


def log_log_points(image, box_sizes):
    # the points of the plot: (log(1 / size), log(count)), only for the sizes with at least one box
    points = []
    for size in box_sizes:
        count = count_boxes(image, size)
        if count > 0:
            points.append((math.log(1 / size), math.log(count)))
    return points


def fractal_dimension(image, box_sizes):
    # the slope of the best line through the points of the plot (least squares)
    points = log_log_points(image, box_sizes)
    n = len(points)
    if n < 2:
        return 0
    mean_x = 0
    mean_y = 0
    for x, y in points:
        mean_x = mean_x + x / n
        mean_y = mean_y + y / n
    num = 0
    den = 0
    for x, y in points:
        num = num + (x - mean_x) * (y - mean_y)
        den = den + (x - mean_x) ** 2
    return num / den


def show_plot(points):
    # the plot as a table: one line for each box size
    for x, y in points:
        print("  log(1/size) =", round(x, 2), " log(count) =", round(y, 2))


def count_pixels(canvas):
    total = 0
    for row in canvas:
        total = total + sum(row)
    return total


def show(canvas):
    # small text picture of the canvas
    for row in canvas:
        line = ""
        for p in row:
            if p == 1:
                line = line + "#"
            else:
                line = line + "."
        print("  " + line)


def check(name, result, expected):
    if result == expected:
        print("OK", name, "->", result)
    else:
        print("FAIL", name, "->", result, "but expected", expected)


def run_tests():
    print("Sierpinski triangle")
    small = new_canvas(16, 16)
    check("depth 1 on 16x16 draws 3 triangles", draw_sierpinski(small, 0, 0, 15, 1), 3)
    show(small)
    for d in [0, 1, 2, 5]:
        c = new_canvas(256, 256)
        check("depth " + str(d) + ": number of triangles = 3^" + str(d), draw_sierpinski(c, 0, 0, 255, d), 3 ** d)
    c = new_canvas(512, 512)
    draw_sierpinski(c, 0, 0, 511, 8)
    dim = fractal_dimension(c, [2, 4, 8, 16, 32, 64])
    check("dimension of Sierpinski depth 8 close to log 3 / log 2 = 1.585", abs(dim - 1.585) < 0.05, True)
    print("  measured:", round(dim, 3))
    show_plot(log_log_points(c, [2, 4, 8, 16, 32, 64]))
    check("6 box sizes give 6 points of the plot", len(log_log_points(c, [2, 4, 8, 16, 32, 64])), 6)

    print("\nFractal tree")
    t = new_canvas(64, 64)
    check("depth 0: one line (leaf)", draw_tree(t, 32, 63, 20, 90, 0), 1)
    for d in [1, 3, 6]:
        t = new_canvas(256, 256)
        check("depth " + str(d) + ": lines = 2^(depth + 1) - 1", draw_tree(t, 128, 255, 70, 90, d), 2 ** (d + 1) - 1)
    t = new_canvas(32, 32)
    draw_tree(t, 16, 31, 10, 90, 3)
    show(t)

    print("\nFractal dimension of known shapes")
    line = new_canvas(256, 256)
    draw_line(line, 0, 100, 255, 100)
    check("straight line -> 1", round(fractal_dimension(line, [1, 2, 4, 8, 16, 32]), 2), 1.0)
    square = new_canvas(256, 256)
    for row in range(256):
        for col in range(256):
            square[row][col] = 1
    check("filled square -> 2", round(fractal_dimension(square, [1, 2, 4, 8, 16, 32]), 2), 2.0)

    print("\nEdge cases")
    tiny = new_canvas(8, 8)
    draw_sierpinski(tiny, 0, 0, 7, 6)
    check("depth 6 on 8x8: smaller than a pixel, no crash, inside the canvas", count_pixels(tiny) <= 64, True)
    out = new_canvas(10, 10)
    draw_line(out, -5, -5, 20, 20)
    check("line partly outside the canvas: only 10 pixels drawn", count_pixels(out), 10)
    check("empty image -> dimension 0", fractal_dimension(new_canvas(16, 16), [1, 2, 4]), 0)
    check("one box size only -> dimension 0", fractal_dimension(square, [4]), 0)


if __name__ == "__main__":
    run_tests()
