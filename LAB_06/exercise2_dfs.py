# Exercise 2 - Graph Traversals: DFS for Social Network Analysis
# The same SocialGraph of exercise 1; here we only need the adjacency linked list.
# The friends of a user are visited in the order of their list. None is the NULL pointer.

import sys


class FriendNode:
    def __init__(self, user):
        self.user = user
        self.next = None


class SocialGraph:
    def __init__(self, num_users):
        self.num_users = num_users
        self.num_edges = 0
        self.adj = [None] * num_users


def add_to_list(g, u, v):
    node = FriendNode(v)
    if g.adj[u] is None:
        g.adj[u] = node
    else:
        p = g.adj[u]
        while p.next is not None:
            p = p.next
        p.next = node


def add_friendship(g, u, v):
    if u != v and v not in get_friends(g, u):
        add_to_list(g, u, v)
        add_to_list(g, v, u)
        g.num_edges = g.num_edges + 1


def get_friends(g, u):
    friends = []
    p = g.adj[u]
    while p is not None:
        friends.append(p.user)
        p = p.next
    return friends


# PART A - RECURSIVE DFS

def dfs_recursive(g, start_user):
    visited = [False] * g.num_users
    order = []
    dfs_visit(g, start_user, visited, order)
    return order


def dfs_visit(g, u, visited, order):
    visited[u] = True
    order.append(u)
    p = g.adj[u]
    while p is not None:
        if not visited[p.user]:
            dfs_visit(g, p.user, visited, order)
        p = p.next


# PART B - ITERATIVE DFS WITH AN EXPLICIT STACK

def dfs_iterative(g, start_user):
    visited = [False] * g.num_users
    order = []
    stack = [start_user]
    while len(stack) > 0:
        u = stack.pop()
        # a user can be on the stack more than one time, we visit it only the first time
        if not visited[u]:
            visited[u] = True
            order.append(u)
            friends = get_friends(g, u)
            # in reverse order, so the first friend is popped first (same order as the recursive DFS)
            for i in range(len(friends) - 1, -1, -1):
                if not visited[friends[i]]:
                    stack.append(friends[i])
    return order


# PART C AND D - CONNECTED COMPONENTS

def find_connected_components(g):
    visited = [False] * g.num_users
    components = []
    for u in range(g.num_users):
        if not visited[u]:
            # a new circle: the DFS from u marks all its users
            component = []
            dfs_visit(g, u, visited, component)
            components.append(component)
    return components


def is_connected(g):
    return len(find_connected_components(g)) == 1


# PART E AND F - PATHS

def has_path(g, start_user, target_user):
    # the search stops as soon as the target is found
    return len(find_path(g, start_user, target_user)) > 0


def find_path(g, start_user, target_user):
    visited = [False] * g.num_users
    path = []
    search_path(g, start_user, target_user, visited, path)
    # empty list if there is no path
    return path


# path contains the users from start to u; returns True when the target is found
def search_path(g, u, target, visited, path):
    visited[u] = True
    path.append(u)
    if u == target:
        return True
    found = False
    p = g.adj[u]
    while not found and p is not None:
        if not visited[p.user]:
            found = search_path(g, p.user, target, visited, path)
        p = p.next
    if not found:
        # dead end: u is not on the path
        path.pop()
    return found


# ANALYTICS

def get_connected_components_sizes(g):
    sizes = []
    for c in find_connected_components(g):
        sizes.append(len(c))
    return sizes


def find_largest_component(g):
    largest = []
    for c in find_connected_components(g):
        if len(c) > len(largest):
            largest = c
    return largest


def find_isolated_users(g):
    isolated = []
    for u in range(g.num_users):
        if g.adj[u] is None:
            isolated.append(u)
    return isolated


NAMES = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Hugo", "Ines", "Jack"]


def lab_graph():
    # the example graph of exercise 1
    g = SocialGraph(10)
    for u, v in [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (6, 7), (7, 8)]:
        add_friendship(g, u, v)
    return g


def chain(n):
    # n users in a line: 0 - 1 - 2 - ... - (n - 1)
    g = SocialGraph(n)
    for u in range(n - 1):
        add_friendship(g, u, u + 1)
    return g


def names(users):
    out = []
    for u in users:
        out.append(NAMES[u])
    return out


def check(name, result, expected):
    if result == expected:
        print("OK", name, "->", result)
    else:
        print("FAIL", name, "->", result, "but expected", expected)


def run_tests():
    print("Our example graph")
    g = lab_graph()
    order = ["Alice", "Bob", "Diana", "Charlie", "Eve", "Frank"]
    check("dfs_recursive(Alice)", names(dfs_recursive(g, 0)), order)
    check("dfs_iterative(Alice) = recursive order", names(dfs_iterative(g, 0)), order)
    comps = find_connected_components(g)
    check("find_connected_components", [names(comps[0]), names(comps[1]), names(comps[2])],
          [order, ["Grace", "Hugo", "Ines"], ["Jack"]])
    check("is_connected", is_connected(g), False)
    check("has_path(Alice, Frank), (Alice, Grace)", (has_path(g, 0, 5), has_path(g, 0, 6)), (True, False))
    check("find_path(Alice, Frank)", names(find_path(g, 0, 5)), ["Alice", "Bob", "Diana", "Eve", "Frank"])
    # DFS does not give the shortest path: Alice and Charlie are friends
    check("find_path(Alice, Charlie) is not the shortest", names(find_path(g, 0, 2)), ["Alice", "Bob", "Diana", "Charlie"])
    check("get_connected_components_sizes", get_connected_components_sizes(g), [6, 3, 1])
    check("find_largest_component", names(find_largest_component(g)), order)
    check("find_isolated_users", names(find_isolated_users(g)), ["Jack"])

    print("\nEdge cases")
    check("DFS from an isolated user", names(dfs_iterative(g, 9)), ["Jack"])
    check("path to yourself", (has_path(g, 3, 3), names(find_path(g, 3, 3))), (True, ["Diana"]))
    check("no path: find_path(Alice, Jack)", find_path(g, 0, 9), [])
    empty = SocialGraph(0)
    check("0 users: components, connected, isolated", (find_connected_components(empty), is_connected(empty), find_isolated_users(empty)), ([], False, []))
    one = SocialGraph(1)
    check("1 user: connected, isolated", (is_connected(one), find_isolated_users(one)), (True, [0]))
    alone = SocialGraph(3)
    check("3 users without friends: sizes, largest", (get_connected_components_sizes(alone), find_largest_component(alone)), ([1, 1, 1], [0]))
    add_friendship(g, 5, 6)
    check("one friendship joins two circles (Frank, Grace)", get_connected_components_sizes(g), [9, 1])

    print("\nVery long chain of users (5000)")
    print("  Python recursion limit:", sys.getrecursionlimit())
    c = chain(5000)
    crashed = False
    try:
        dfs_recursive(c, 0)
    except RecursionError:
        crashed = True
    check("recursive DFS crashes with RecursionError", crashed, True)
    check("iterative DFS still works", len(dfs_iterative(c, 0)), 5000)


if __name__ == "__main__":
    run_tests()
