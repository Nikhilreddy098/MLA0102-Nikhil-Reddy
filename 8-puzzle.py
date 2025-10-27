from collections import deque
def print_board(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()
def get_moves(state):
    pos = state.index(0)
    moves = []
    if pos not in [0,1,2]: moves.append(pos-3)   
    if pos not in [6,7,8]: moves.append(pos+3)   
    if pos not in [0,3,6]: moves.append(pos-1)   
    if pos not in [2,5,8]: moves.append(pos+1)  
    return moves
def bfs(start, goal):
    queue = deque([(start, [])])
    visited = set()
    while queue:
        state, path = queue.popleft()
        if state == goal:
            return path + [state]
        visited.add(tuple(state))
        for move in get_moves(state):
            new_state = state[:]
            i = state.index(0)
            new_state[i], new_state[move] = new_state[move], new_state[i]
            if tuple(new_state) not in visited:
                queue.append((new_state, path + [state]))
    return None
start = [1, 2, 3,
         4, 0, 6,
         7, 5, 8]
goal = [1, 2, 3,
        4, 5, 6,
        7, 8, 0]
path = bfs(start, goal)
print("Steps to reach goal:\n")
for step in path:
    print_board(step)
