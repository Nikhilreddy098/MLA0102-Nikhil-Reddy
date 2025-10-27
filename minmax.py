def minimax(depth, is_max, alpha, beta):
    if depth == 0:
        return 0  # example static score
    if is_max:
        best = -999
        for _ in range(2):  # sample moves
            val = minimax(depth-1, False, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)
            if beta <= alpha: break
        return best
    else:
        best = 999
        for _ in range(2):
            val = minimax(depth-1, True, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)
            if beta <= alpha: break
        return best

print("Best move value:", minimax(3, True, -999, 999))
