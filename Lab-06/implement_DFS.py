# ==========================================
# LAB 06: DEPTH FIRST SEARCH (DFS)
# ==========================================


# ==========================================
# QUESTION 1: DFS ON GIVEN GRAPH
# ==========================================

graph = {
    1: [2, 7, 8],
    2: [3, 6],
    3: [4, 5],
    4: [],
    5: [],
    6: [],
    7: [],
    8: [9, 12],
    9: [10, 11],
    10: [],
    11: [],
    12: []
}


def dfs_graph(start):

    visited = set()
    stack = [start]

    while stack:

        node = stack.pop()

        if node not in visited:

            print(node, end=" ")
            visited.add(node)

            for neighbour in reversed(graph[node]):

                if neighbour not in visited:
                    stack.append(neighbour)


print("QUESTION 1: DFS ON GRAPH")

dfs_graph(1)


# ==========================================
# QUESTION 2: DFS USING STACK ON TREE
# STARTING NODE = A, GOAL NODE = G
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


def dfs_tree(start, goal):

    visited = set()
    stack = [start]

    while stack:

        node = stack.pop()

        if node not in visited:

            print(node, end=" ")
            visited.add(node)

            if node == goal:
                print("\nGoal Found!")
                return

            for neighbour in reversed(tree[node]):

                if neighbour not in visited:
                    stack.append(neighbour)

    print("\nGoal Not Found!")


print("\nQUESTION 2: DFS ON TREE")

dfs_tree('A', 'G')