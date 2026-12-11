# Exercise 3 - Graph Traversals: BFS for Shortest Path Analysis
# The same SocialGraph of exercise 1; here we only need the adjacency linked list.
# The distance between two users is the number of friendships on the shortest path. None is the NULL pointer.

from collections import deque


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


# PART A - BASIC BFS WITH A QUEUE

def bfs(g, start_user):
    visited = [False] * g.num_users
    order = []
    # FIFO queue: the first user that enters is the first that goes out
    queue = deque()
    visited[start_user] = True
    queue.append(start_user)
    while len(queue) > 0:
        # take the oldest user of the queue
        u = queue.popleft()
        order.append(u)
        # read the linked list of the friends of u
        p = g.adj[u]
        while p is not None:
            # a user is marked when it enters the queue, so it enters only one time
            if not visited[p.user]:
                visited[p.user] = True
                queue.append(p.user)
            p = p.next
    return order


# PART B - BFS WITH DISTANCES

# only the reachable users are in the dictionary
def bfs_with_distances(g, start_user):
    # the start is at distance 0; a user in distance is also "visited"
    distance = {start_user: 0}
    queue = deque()
    queue.append(start_user)
    while len(queue) > 0:
        u = queue.popleft()
        p = g.adj[u]
        while p is not None:
            # first time we see this user: its distance is fixed now
            if p.user not in distance:
                # one friendship more than u
                distance[p.user] = distance[u] + 1
                queue.append(p.user)
            p = p.next
    return distance


# PART C AND D - SHORTEST PATH AND DEGREES OF SEPARATION

def shortest_path(g, start_user, target_user):
    # parent[v] = the user from which the BFS reached v
    parent = {start_user: None}
    queue = deque()
    queue.append(start_user)
    # stop as soon as the target has a parent
    while len(queue) > 0 and target_user not in parent:
        u = queue.popleft()
        p = g.adj[u]
        while p is not None:
            if p.user not in parent:
                # u is the user that discovered p.user
                parent[p.user] = u
                queue.append(p.user)
            p = p.next
    path = []
    # target not reached: no path, the list stays empty
    if target_user in parent:
        # go back from the target to the start with the parents
        x = target_user
        while x is not None:
            path.append(x)
            x = parent[x]
        # the path was built from the end, so we turn it
        path.reverse()
    return path


def degrees_of_separation(g, start_user, target_user):
    # number of friendships = number of users in the path - 1 (empty path -> -1)
    path = shortest_path(g, start_user, target_user)
    return len(path) - 1


# PART E - USERS WITHIN K HOPS (the start user is not in the set)

def friends_within_k_hops(g, start_user, k):
    result = set()
    distance = {start_user: 0}
    queue = deque()
    queue.append(start_user)
    while len(queue) > 0:
        u = queue.popleft()
        # the friends of a user at distance k are farther than k, so we stop there
        if distance[u] < k:
            p = g.adj[u]
            while p is not None:
                if p.user not in distance:
                    distance[p.user] = distance[u] + 1
                    # its distance is at most k, so it is in the result
                    result.add(p.user)
                    queue.append(p.user)
                p = p.next
    return result


# ANALYTICS

def compute_average_degrees_of_separation(g):
    # one BFS from every user; every pair is counted two times, the average does not change
    total = 0
    pairs = 0
    for u in range(g.num_users):
        # distances from u to all the users it can reach
        distance = bfs_with_distances(g, u)
        for v in distance:
            # u itself is at distance 0, it is not a pair
            if v != u:
                total = total + distance[v]
                pairs = pairs + 1
    average = 0
    # no pairs if nobody has friends
    if pairs > 0:
        average = total / pairs
    return average


# distance -> number of users at this distance; -1 = users that can not be reached
def get_distance_distribution(g, start_user):
    distance = bfs_with_distances(g, start_user)
    distribution = {}
    for v in range(g.num_users):
        if v != start_user:
            # -1 if the BFS never reached v
            d = -1
            if v in distance:
                d = distance[v]
            # count one more user at distance d
            if d in distribution:
                distribution[d] = distribution[d] + 1
            else:
                distribution[d] = 1
    return distribution


def recommend_friends(g, start_user, max_recommendations=5):
    friends = get_friends(g, start_user)
    # mutual[v] = number of friends in common with a friend of a friend v
    mutual = {}
    # distance 1: the friends; distance 2: the friends of the friends
    for f in friends:
        for v in get_friends(g, f):
            # skip the user and the users that are already friends
            if v != start_user and v not in friends:
                # f is one more friend in common with v
                if v in mutual:
                    mutual[v] = mutual[v] + 1
                else:
                    mutual[v] = 1
    # take the best one each time: more friends in common first, then the smallest id
    recommendations = []
    while len(recommendations) < max_recommendations and len(mutual) > 0:
        best = None
        for v in mutual:
            if best is None or mutual[v] > mutual[best] or (mutual[v] == mutual[best] and v < best):
                best = v
        recommendations.append(best)
        # remove it, so the next turn finds the second best
        del mutual[best]
    return recommendations


NAMES = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Hugo", "Ines", "Jack"]


def lab_graph():
    # the example graph of exercise 1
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
    print("Our example graph")
    g = lab_graph()
    check("bfs(Alice)", names(bfs(g, 0)), ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank"])
    check("bfs_with_distances(Alice)", bfs_with_distances(g, 0), {0: 0, 1: 1, 2: 1, 3: 2, 4: 3, 5: 4})
    check("shortest_path(Alice, Frank)", names(shortest_path(g, 0, 5)), ["Alice", "Bob", "Diana", "Eve", "Frank"])
    check("shortest_path(Alice, Charlie) (DFS found 3 friendships)", names(shortest_path(g, 0, 2)), ["Alice", "Charlie"])
    check("degrees_of_separation(Alice, Frank)", degrees_of_separation(g, 0, 5), 4)
    check("friends_within_k_hops(Alice, 2)", set(names(friends_within_k_hops(g, 0, 2))), {"Bob", "Charlie", "Diana"})
    # 18 pairs of connected users: 15 in the first circle (sum 29) and 3 in the second (sum 4)
    check("compute_average_degrees_of_separation = 33 / 18", round(compute_average_degrees_of_separation(g), 4), 1.8333)
    check("get_distance_distribution(Alice)", get_distance_distribution(g, 0), {1: 2, 2: 1, 3: 1, 4: 1, -1: 4})
    check("recommend_friends(Bob)", names(recommend_friends(g, 1)), ["Charlie", "Eve"])
    check("recommend_friends(Alice)", names(recommend_friends(g, 0)), ["Diana"])

    print("\nEdge cases")
    check("no path: shortest_path, degrees (Alice, Grace)", (shortest_path(g, 0, 6), degrees_of_separation(g, 0, 6)), ([], -1))
    check("yourself: shortest_path, degrees (Diana)", (names(shortest_path(g, 3, 3)), degrees_of_separation(g, 3, 3)), (["Diana"], 0))
    check("k = 0", friends_within_k_hops(g, 0, 0), set())
    check("k bigger than the circle (k = 10)", len(friends_within_k_hops(g, 0, 10)), 5)
    check("isolated user: bfs, recommendations", (names(bfs(g, 9)), recommend_friends(g, 9)), (["Jack"], []))
    check("isolated user: distance distribution", get_distance_distribution(g, 9), {-1: 9})
    check("max_recommendations = 1", names(recommend_friends(g, 1, 1)), ["Charlie"])
    check("max_recommendations = 0", recommend_friends(g, 1, 0), [])
    empty = SocialGraph(3)
    check("3 users without friends: average", compute_average_degrees_of_separation(empty), 0)

    print("\nA circle of 7 users")
    c = SocialGraph(7)
    for u in range(6):
        add_friendship(c, u, u + 1)
    add_friendship(c, 0, 6)
    check("degrees_of_separation(0, 6) uses the short side", degrees_of_separation(c, 0, 6), 1)
    check("degrees_of_separation(0, 3)", degrees_of_separation(c, 0, 3), 3)


if __name__ == "__main__":
    run_tests()
