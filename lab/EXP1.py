
from collections import deque

start = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

moves = {
    'Up': -3,
    'Down': 3,
    'Left': -1,
    'Right': 1
}

def solve():
    queue = deque([(start, [])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            print("Solution:")
            for step in path:
                print(step)
            print("Goal State Reached!")
            return

        zero = state.index(0)
        row, col = divmod(zero, 3)

        for move, change in moves.items():
            new_pos = zero + change

            if move == 'Up' and row == 0:
                continue
            if move == 'Down' and row == 2:
                continue
            if move == 'Left' and col == 0:
                continue
            if move == 'Right' and col == 2:
                continue

            new_state = list(state)
            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero])

            new_state = tuple(new_state)

            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [new_state]))

solve()
