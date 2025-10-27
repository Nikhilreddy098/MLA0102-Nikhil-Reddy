def minimax(depth, is_max, alpha, beta):
    if depth == 0:
        return 0  # base score
    if is_max:
        best = -999
        for val in [1, 2]:  # possible moves
            best = max(best, -val)
            alpha = max(alpha, best)
            if beta <= alpha: break
        return best
    else:
        best = 999
        for val in [1, 2]:
            best = min(best, val)
            beta = min(beta, best)
            if beta <= alpha: break
        return best

print("Best move value for AI:", minimax(3, True, -999, 999))
