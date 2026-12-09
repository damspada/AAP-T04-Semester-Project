# Exercise 1 - Graph Representations for Social Networks
# The users are numbered from 0 to n - 1, the friendships are undirected edges.
# The graph keeps two representations: an adjacency matrix and an adjacency linked list.
# None is used as the NULL pointer of the pseudo-code.


class FriendNode:
    def __init__(self, user):
        self.user = user
        self.next = None


class SocialGraph:
    def __init__(self, num_users):
        self.num_users = num_users
        self.num_edges = 0
        # matrix[u][v] = 1 if u and v are friends, 0 otherwise
        self.matrix = []
        for u in range(num_users):
            self.matrix.append([0] * num_users)
        # adj[u] = head of the linked list of the friends of u
        self.adj = [None] * num_users


def valid_users(g, u, v):
    # two different users that exist (no friendship with yourself)
    return 0 <= u < g.num_users and 0 <= v < g.num_users and u != v


# ADJACENCY MATRIX

def add_friendship_matrix(g, u, v):
    g.matrix[u][v] = 1
    g.matrix[v][u] = 1


def remove_friendship_matrix(g, u, v):
    g.matrix[u][v] = 0
    g.matrix[v][u] = 0


def are_friends_matrix(g, u, v):
    return g.matrix[u][v] == 1


def get_friends_matrix(g, u):
    # we have to read the whole row of u
    friends = []
    for v in range(g.num_users):
        if g.matrix[u][v] == 1:
            friends.append(v)
    return friends


def get_degree_matrix(g, u):
    degree = 0
    for v in range(g.num_users):
        degree = degree + g.matrix[u][v]
    return degree


def get_num_edges_matrix(g):
    # every friendship is two 1 in the matrix
    ones = 0
    for u in range(g.num_users):
        for v in range(g.num_users):
            ones = ones + g.matrix[u][v]
    return ones // 2


# ADJACENCY LINKED LIST

# v is added at the end of the list of u, so the friends stay in the order they were added
def add_to_list(g, u, v):
    node = FriendNode(v)
    if g.adj[u] is None:
        g.adj[u] = node
    else:
        p = g.adj[u]
        while p.next is not None:
            p = p.next
        p.next = node


def remove_from_list(g, u, v):
    prev = None
    p = g.adj[u]
    while p is not None and p.user != v:
        prev = p
        p = p.next
    if p is not None:
        if prev is None:
            g.adj[u] = p.next
        else:
            prev.next = p.next


def add_friendship_list(g, u, v):
    add_to_list(g, u, v)
    add_to_list(g, v, u)


def remove_friendship_list(g, u, v):
    remove_from_list(g, u, v)
    remove_from_list(g, v, u)


def are_friends_list(g, u, v):
    p = g.adj[u]
    while p is not None and p.user != v:
        p = p.next
    return p is not None


def get_friends_list(g, u):
    friends = []
    p = g.adj[u]
    while p is not None:
        friends.append(p.user)
        p = p.next
    return friends


def get_degree_list(g, u):
    degree = 0
    p = g.adj[u]
    while p is not None:
        degree = degree + 1
        p = p.next
    return degree


def get_num_edges_list(g):
    # every friendship is in two lists
    total = 0
    for u in range(g.num_users):
        total = total + get_degree_list(g, u)
    return total // 2


# OPERATIONS ON THE SOCIAL GRAPH (both representations are updated)

def add_friendship(g, u, v):
    added = False
    if valid_users(g, u, v) and not are_friends_matrix(g, u, v):
        add_friendship_matrix(g, u, v)
        add_friendship_list(g, u, v)
        g.num_edges = g.num_edges + 1
        added = True
    return added


def remove_friendship(g, u, v):
    removed = False
    if valid_users(g, u, v) and are_friends_matrix(g, u, v):
        remove_friendship_matrix(g, u, v)
        remove_friendship_list(g, u, v)
        g.num_edges = g.num_edges - 1
        removed = True
    return removed


def get_num_users(g):
    return g.num_users


def get_num_edges(g):
    return g.num_edges


# GRAPH PROPERTIES

def is_complete_graph(g):
    # every user has n - 1 friends
    complete = True
    u = 0
    while complete and u < g.num_users:
        if get_degree_list(g, u) != g.num_users - 1:
            complete = False
        u = u + 1
    return complete


def graph_density(g):
    n = g.num_users
    density = 0
    if n > 1:
        density = 2 * g.num_edges / (n * (n - 1))
    return density


# degree -> number of users with this degree
def degree_distribution(g):
    distribution = {}
    for u in range(g.num_users):
        d = get_degree_list(g, u)
        if d in distribution:
            distribution[d] = distribution[d] + 1
        else:
            distribution[d] = 1
    return distribution


# CONVERSIONS

def matrix_to_list(matrix):
    n = len(matrix)
    adj = [None] * n
    for u in range(n):
        # we go from the end of the row, so we can add at the head and keep the order
        for v in range(n - 1, -1, -1):
            if matrix[u][v] == 1:
                node = FriendNode(v)
                node.next = adj[u]
                adj[u] = node
    return adj


def list_to_matrix(adj):
    n = len(adj)
    matrix = []
    for u in range(n):
        matrix.append([0] * n)
    for u in range(n):
        p = adj[u]
        while p is not None:
            matrix[u][p.user] = 1
            p = p.next
    return matrix


def list_users(adj, u):
    out = []
    p = adj[u]
    while p is not None:
        out.append(p.user)
        p = p.next
    return out


NAMES = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Hugo", "Ines", "Jack"]


def lab_graph():
    # our example: Alice ... Frank are one circle, Grace, Hugo and Ines another one, Jack has no friends
    g = SocialGraph(10)
    for u, v in [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (4, 5), (6, 7), (7, 8)]:
        add_friendship(g, u, v)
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
    print("Our example graph (10 users, 8 friendships)")
    g = lab_graph()
    check("get_num_users, get_num_edges", (get_num_users(g), get_num_edges(g)), (10, 8))
    check("number of edges counted in the matrix and in the list", (get_num_edges_matrix(g), get_num_edges_list(g)), (8, 8))
    check("are_friends(Alice, Bob): matrix, list", (are_friends_matrix(g, 0, 1), are_friends_list(g, 0, 1)), (True, True))
    check("are_friends(Alice, Diana): matrix, list", (are_friends_matrix(g, 0, 3), are_friends_list(g, 0, 3)), (False, False))
    check("get_friends(Diana): matrix", names(get_friends_matrix(g, 3)), ["Bob", "Charlie", "Eve"])
    check("get_friends(Diana): list", names(get_friends_list(g, 3)), ["Bob", "Charlie", "Eve"])
    check("get_degree(Diana): matrix, list", (get_degree_matrix(g, 3), get_degree_list(g, 3)), (3, 3))
    check("is_complete_graph", is_complete_graph(g), False)
    check("graph_density = 16 / 90", round(graph_density(g), 4), 0.1778)
    check("degree_distribution", degree_distribution(g), {2: 5, 3: 1, 1: 3, 0: 1})

    print("\nAdd and remove")
    check("add a friendship that exists (Bob, Alice)", add_friendship(g, 1, 0), False)
    check("edges after the duplicate", get_num_edges(g), 8)
    check("friendship with yourself", add_friendship(g, 2, 2), False)
    check("user that does not exist", add_friendship(g, 0, 42), False)
    check("add (Frank, Grace)", add_friendship(g, 5, 6), True)
    check("Frank and Grace are friends in both", (are_friends_matrix(g, 6, 5), are_friends_list(g, 6, 5)), (True, True))
    check("remove (Frank, Grace)", remove_friendship(g, 5, 6), True)
    check("removed in both", (are_friends_matrix(g, 5, 6), are_friends_list(g, 6, 5)), (False, False))
    check("remove a friendship that does not exist", remove_friendship(g, 0, 9), False)
    check("remove the first friend of the list (Bob from Alice)", remove_friendship(g, 0, 1) and get_friends_list(g, 0) == [2], True)
    add_friendship(g, 0, 1)

    print("\nConversions")
    g = lab_graph()
    adj = matrix_to_list(g.matrix)
    same = True
    for u in range(10):
        if list_users(adj, u) != get_friends_list(g, u):
            same = False
    check("matrix_to_list gives the same lists", same, True)
    check("list_to_matrix gives the same matrix", list_to_matrix(g.adj) == g.matrix, True)

    print("\nEdge cases")
    k4 = SocialGraph(4)
    for u in range(4):
        for v in range(u + 1, 4):
            add_friendship(k4, u, v)
    check("4 users all friends: complete, density", (is_complete_graph(k4), graph_density(k4)), (True, 1.0))
    one = SocialGraph(1)
    check("1 user: complete, density, edges", (is_complete_graph(one), graph_density(one), get_num_edges(one)), (True, 0, 0))
    empty = SocialGraph(0)
    check("0 users: density, distribution", (graph_density(empty), degree_distribution(empty)), (0, {}))
    alone = SocialGraph(3)
    check("3 users without friends: distribution, complete", (degree_distribution(alone), is_complete_graph(alone)), ({0: 3}, False))


if __name__ == "__main__":
    run_tests()
