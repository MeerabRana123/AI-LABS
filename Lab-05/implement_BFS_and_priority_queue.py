# ==========================================
# LAB 05: BREADTH FIRST SEARCH (BFS)
# ==========================================

from collections import deque
import heapq


# ==========================================
# QUESTION 1: BFS ON GIVEN GRAPH
# ==========================================

graph = {
    0: [1, 4],
    1: [0, 4, 3, 2],
    2: [1, 3],
    3: [4, 1, 2],
    4: [0, 1, 3]
}


def bfs_graph(start):

    visited = set()
    queue = deque()

    visited.add(start)
    queue.append(start)

    while queue:

        node = queue.popleft()
        print(node, end=" ")

        for neighbour in graph[node]:

            if neighbour not in visited:

                visited.add(neighbour)
                queue.append(neighbour)


print("QUESTION 1: BFS ON GRAPH")
bfs_graph(0)


# ==========================================
# QUESTION 2: BFS ON TREE (A TO G)
# ==========================================

tree = {
    'A': ['B', 'F', 'D', 'E'],
    'B': ['K', 'J'],
    'F': [],
    'D': ['G'],
    'E': ['C', 'H', 'I'],
    'K': ['N', 'M'],
    'J': [],
    'G': [],
    'C': [],
    'H': [],
    'I': ['L'],
    'N': [],
    'M': [],
    'L': []
}


def bfs_tree(start, goal):

    visited = set()
    queue = deque([start])

    visited.add(start)

    while queue:

        node = queue.popleft()
        print(node, end=" ")

        if node == goal:
            print("\nGoal Found!")
            return

        for neighbour in tree[node]:

            if neighbour not in visited:

                visited.add(neighbour)
                queue.append(neighbour)


print("\nQUESTION 2: BFS ON TREE")
bfs_tree('A', 'G')


# ==========================================
# QUESTION 3: IMPLEMENT PRIORITY QUEUE
# ==========================================

priority_queue = []

heapq.heappush(priority_queue, (3, "Task C"))
heapq.heappush(priority_queue, (1, "Task A"))
heapq.heappush(priority_queue, (2, "Task B"))

print("\nQUESTION 3: PRIORITY QUEUE")

while priority_queue:

    priority, task = heapq.heappop(priority_queue)

    print(priority, task)