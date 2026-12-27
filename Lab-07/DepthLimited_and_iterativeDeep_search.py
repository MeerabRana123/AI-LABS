# Lab 7: Depth Limited Search and Iterative Deepening Search

# 1. Represent the Tree

tree = {
    'A': ['B', 'F', 'D', 'E'],
    'B': ['K', 'J'],
    'K': ['N', 'M'],
    'D': ['G'],
    'E': ['C', 'H', 'I'],
    'I': ['L'],
    'F': [],
    'J': [],
    'N': [],
    'M': [],
    'G': [],
    'C': [],
    'H': [],
    'L': []
}


# 2. Depth Limited Search (DLS)

def DLS(node, goal, limit, path, visited):

    visited.append(node)

    if node == goal:
        return path + [node]

    if limit <= 0:
        return None

    for child in tree[node]:

        result = DLS(
            child,
            goal,
            limit - 1,
            path + [node],
            visited
        )

        if result is not None:
            return result

    return None


# 3. Apply DLS

start = 'A'
goal = 'G'
depth_limit = 2

dls_visited = []

dls_path = DLS(
    start, goal, depth_limit, [], dls_visited
)

print("========== DLS ==========")
print("Traversal:", dls_visited)
print("Solution Path:", dls_path)


# 4. Iterative Deepening Search (IDDFS)

def IDDFS(start, goal, max_depth):

    for depth in range(max_depth + 1):

        visited = []

        print("\nDepth Limit:", depth)

        result = DLS(
            start, goal, depth, [], visited
        )

        print("Traversal:", visited)

        if result is not None:
            print("Goal Found!")
            return result

    return None


# 5. Apply IDDFS

iddfs_path = IDDFS(start, goal, depth_limit)

print("\n========== IDDFS ==========")
print("Solution Path:", iddfs_path)


# 6. Compare DLS and IDDFS

print("\n========== COMPARISON ==========")

if dls_path is not None and iddfs_path is not None:

    print("DLS Path:", dls_path)
    print("IDDFS Path:", iddfs_path)

    print("DLS Path Cost:", len(dls_path) - 1)
    print("IDDFS Path Cost:", len(iddfs_path) - 1)

    if dls_path == iddfs_path:

        print("Both algorithms found the same path.")
        print("Best Path: A -> D -> G")

    elif len(dls_path) < len(iddfs_path):

        print("DLS found the shorter path.")

    elif len(iddfs_path) < len(dls_path):

        print("IDDFS found the shorter path.")

    else:

        print("Both paths have equal cost.")

    print("\nConclusion:")
    print("Both algorithms successfully found the goal G.")
    print("DLS uses a fixed depth limit.")
    print("IDDFS increases the depth limit gradually.")
    print("IDDFS is preferable when goal depth is unknown.")

else:

    print("Goal not found by both algorithms.")