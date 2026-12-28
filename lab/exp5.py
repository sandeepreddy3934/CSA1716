
from collections import deque

def valid(m, c):
    if m < 0 or c < 0 or m > 3 or c > 3:
        return False

    if m > 0 and m < c:
        return False

    rm, rc = 3-m, 3-c

    if rm > 0 and rm < rc:
        return False

    return True

def solve():
    moves = [(1, 0), (2, 0), (0, 1),
             (0, 2), (1, 1)]

    start = (3, 3, 1)
    goal = (0, 0, 0)

    queue = deque([(start, [])])
    visited = {start}

    while queue:
        state, path = queue.popleft()

        if state == goal:
            for step in path + [state]:
                print(step)
            return

        m, c, boat = state

        for dm, dc in moves:
            if boat == 1:
                new_state = (m-dm, c-dc, 0)
            else:
                new_state = (m+dm, c+dc, 1)

            nm, nc, nb = new_state

            if valid(nm, nc) and new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [state]))

solve()
