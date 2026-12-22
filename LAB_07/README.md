# LAB_07

Team 04: Damiano Spadaccini, Nicolò Romanelli

| Exercise | Assigned to | Solution | Time | Space |
| --- | --- | --- | --- | --- |
| 1 - Divide & Conquer: Spatial Splitting | Damiano Spadaccini | recursive split in 4 quadrants, each quadrant receives only its points, empty regions stop at once | split_region O(4^k), find_dense_regions O(N log L) | O(depth + regions) |
| 2 - Fractal Drawing: Recursive Shapes | Nicolò Romanelli | Sierpinski triangle and fractal tree on a grid of pixels, fractal dimension with box counting | Sierpinski O(3^d), tree O(2^d), dimension O(pixels * box sizes) | O(pixels) |
| 3 - Procedural Generation: Recursive Patterns | Damiano Spadaccini | midpoint displacement and recursive diamond-square, the offset is halved at each level | midpoints O(2^d), terrain and artifacts O(cells) | O(cells) |

No external library: the canvas is a list of lists of pixels (0 or 1) and random.seed is fixed in the tests.

Each file can be run alone and prints OK or FAIL for every test:

```
python3 exercise1_spatial_splitting.py
python3 exercise2_fractals.py
python3 exercise3_procedural_generation.py
```

The report with pseudo-code, answers and tests is `T04_LAB7_BFM.pdf`.
