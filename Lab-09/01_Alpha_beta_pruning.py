
# Alpha-Beta Pruning Algorithm

def alpha_beta(node, depth, alpha, beta, maximizing_player):

    # Base condition: if terminal node or depth is zero
    if depth == 0 or isinstance(node, int):
        return node

    if maximizing_player:
        max_eval = float('-inf')

        for child in node:
            evaluation = alpha_beta(
                child, depth - 1, alpha, beta, False
            )

            max_eval = max(max_eval, evaluation)
            alpha = max(alpha, max_eval)

            # Pruning condition
            if beta <= alpha:
                break

        return max_eval

    else:
        min_eval = float('inf')

        for child in node:
            evaluation = alpha_beta(
                child, depth - 1, alpha, beta, True
            )

            min_eval = min(min_eval, evaluation)
            beta = min(beta, min_eval)

            # Pruning condition
            if beta <= alpha:
                break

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
result = alpha_beta(
    game_tree, 3,
    float('-inf'),
    float('inf'),
    True
)

print("Optimal value:", result)
