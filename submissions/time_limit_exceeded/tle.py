"""
TIME LIMIT EXCEEDED: runs BFS over (row, col, t) without reducing time modulo T.

On short reachable cases, it finds the exact shortest path. However:
- On CAUGHT cases where Michael is not detected at t = 0 and can wait or move
  in a safe region, the state space (row, col, t) is infinite, so BFS never
  terminates.
- Even on long reachable cases (e.g. long mazes), tracking exact t instead of
  t mod T causes quadratic O(R * C * D) state explosion.
"""

import sys
from collections import deque


def main():
    data = sys.stdin.read().split()
    R, C, T, G = map(int, data[:4])
    grid = data[4:4 + R]
    p = 4 + R

    moves = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1), 'S': (0, 0)}
    watched = [[[False] * C for _ in range(R)] for _ in range(T)]

    for _ in range(G):
        r = int(data[p]) - 1
        c = int(data[p + 1]) - 1
        patrol = data[p + 2]
        p += 3
        for t in range(T):
            watched[t][r][c] = True
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                while 0 <= nr < R and 0 <= nc < C and grid[nr][nc] != '#':
                    watched[t][nr][nc] = True
                    nr += dr
                    nc += dc
            dr, dc = moves[patrol[t]]
            r += dr
            c += dc

    sr = sc = br = bc = -1
    for i in range(R):
        for j in range(C):
            if grid[i][j] == 'S':
                sr, sc = i, j
            elif grid[i][j] == 'B':
                br, bc = i, j

    if watched[0][sr][sc]:
        print("CAUGHT")
        return

    # BUG (TLE): tracks exact time t instead of (t % T), causing infinite search
    # on non-immediately-caught CAUGHT cases and quadratic blowup on long paths.
    seen = {(sr, sc, 0)}
    q = deque([(sr, sc, 0)])

    while q:
        r, c, t = q.popleft()
        if r == br and c == bc:
            print(t)
            return
        nt = t + 1
        phase = nt % T
        for dr, dc in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if (
                0 <= nr < R
                and 0 <= nc < C
                and grid[nr][nc] != '#'
                and not watched[phase][nr][nc]
                and (nr, nc, nt) not in seen
            ):
                seen.add((nr, nc, nt))
                q.append((nr, nc, nt))

    print("CAUGHT")


if __name__ == "__main__":
    main()

