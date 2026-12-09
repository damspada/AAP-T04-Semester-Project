# LAB_06

Team 04: Damiano Spadaccini, Nicolò Romanelli

| Exercise | Assigned to | Solution | Time | Space |
| --- | --- | --- | --- | --- |
| 1 - Graph Representations for Social Networks | Damiano Spadaccini | one SocialGraph with an adjacency matrix and an adjacency linked list, always updated together | matrix: O(1) are_friends, O(n) get_friends; list: O(deg) | matrix O(n^2), list O(n + m) |
| 2 - DFS for Social Network Analysis | Damiano Spadaccini | recursive DFS and iterative DFS with an explicit stack, components, paths | O(n + m) | O(n) |
| 3 - BFS for Shortest Path Analysis | Nicolò Romanelli | BFS with a queue, distances, parents for the shortest path, friends of friends | O(n + m), recommend_friends O(d^2) | O(n) |

All the tests use the same example network of 10 users (two friendship circles and one user without friends).

Each file can be run alone and prints OK or FAIL for every test:

```
python3 exercise1_graph_representations.py
python3 exercise2_dfs.py
python3 exercise3_bfs.py
```

The report with pseudo-code, answers, complexity analysis and tests is `T04_LAB6_BFM.pdf`.
