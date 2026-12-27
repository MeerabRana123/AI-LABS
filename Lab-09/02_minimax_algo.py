
# Minimax Algorithm

def minimax(node, depth, maximizing_player):

    # Base condition: if terminal node or depth is zero
    if depth == 0 or isinstance(node, int):
        return node

    if maximizing_player:
        max_eval = float('-inf')

        for child in node:
            evaluation = minimax(child, depth - 1, False)
            max_eval = max(max_eval, evaluation)

        return max_eval

    else:
        min_eval = float('inf')

        for child in node:
            evaluation = minimax(child, depth - 1, True) 
            min_eval = min(min_eval, evaluation)

        return min_eval


# Game Tree
game_tree = [
    [
        [-1, 4],
        [2, 6]
    ],
    [
        [-3, -5],
        [0, 7]
    ]
]

# Initial call
result = minimax(game_tree, 3, True)

print("Optimal value:", result)
