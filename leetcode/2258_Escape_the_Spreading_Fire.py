# You are given a 0-indexed 2D integer array grid of size m x n which represents a field. Each cell has one of three values:

# 0 represents grass,
# 1 represents fire,
# 2 represents a wall that you and fire cannot pass through.
# You are situated in the top-left cell, (0, 0), and you want to travel to the safehouse at the bottom-right cell, (m - 1, n - 1). Every minute, you may move to an adjacent grass cell. After your move, every fire cell will spread to all adjacent cells that are not walls.

# Return the maximum number of minutes that you can stay in your initial position before moving while still safely reaching the safehouse. If this is impossible, return -1. If you can always reach the safehouse regardless of the minutes stayed, return 109.

# Note that even if the fire spreads to the safehouse immediately after you have reached it, it will be counted as safely reaching the safehouse.

# A cell is adjacent to another cell if the former is directly north, east, south, or west of the latter (i.e., their sides are touching).



# Example 1:


# Input: grid = [[0,2,0,0,0,0,0],[0,0,0,2,2,1,0],[0,2,0,0,1,2,0],[0,0,2,2,2,0,2],[0,0,0,0,0,0,0]]
# Output: 3
# Explanation: The figure above shows the scenario where you stay in the initial position for 3 minutes.
# You will still be able to safely reach the safehouse.
# Staying for more than 3 minutes will not allow you to safely reach the safehouse.
# Example 2:


# Input: grid = [[0,0,0,0],[0,1,2,0],[0,2,0,0]]
# Output: -1
# Explanation: The figure above shows the scenario where you immediately move towards the safehouse.
# Fire will spread to any cell you move towards and it is impossible to safely reach the safehouse.
# Thus, -1 is returned.
# Example 3:


# Input: grid = [[0,0,0],[2,2,0],[1,2,0]]
# Output: 1000000000
# Explanation: The figure above shows the initial grid.
# Notice that the fire is contained by walls and you will always be able to safely reach the safehouse.
# Thus, 109 is returned.


# Constraints:

# m == grid.length
# n == grid[i].length
# 2 <= m, n <= 300
# 4 <= m * n <= 2 * 104
# grid[i][j] is either 0, 1, or 2.
# grid[0][0] == grid[m - 1][n - 1] == 0
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# Brute Force Solution

python

class Solution:
    def maximumMinutes(self, grid: List[List[int]]) -> int:
        from collections import deque

        m, n = len(grid), len(grid[0])
        INF = 10**9

        fire = [[INF] * n for _ in range(m)]
        q = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fire[i][j] = 0
                    q.append((i, j))

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while q:
            r, c = q.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    if grid[nr][nc] == 0 and fire[nr][nc] == INF:
                        fire[nr][nc] = fire[r][c] + 1
                        q.append((nr, nc))

        def canReach(wait):
            if wait >= fire[0][0]:
                return False

            q = deque([(0, 0, wait)])
            visited = {(0, 0)}

            while q:
                r, c, time = q.popleft()

                if (r, c) == (m - 1, n - 1):
                    return time <= fire[r][c]

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    nt = time + 1

                    if not (0 <= nr < m and 0 <= nc < n):
                        continue

                    if grid[nr][nc] != 0 or (nr, nc) in visited:
                        continue

                    if (nr, nc) == (m - 1, n - 1):
                        if nt <= fire[nr][nc]:
                            return True
                    elif nt < fire[nr][nc]:
                        visited.add((nr, nc))
                        q.append((nr, nc, nt))

            return False

        for wait in range(m * n + 1):
            if canReach(wait):
                if wait == m * n:
                    return 10**9
            else:
                return wait - 1

        return -1

Optimal Solution (Binary Search + BFS)

python

class Solution:
    def maximumMinutes(self, grid: List[List[int]]) -> int:
        from collections import deque

        m, n = len(grid), len(grid[0])
        INF = 10**9

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        fire = [[INF] * n for _ in range(m)]
        q = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fire[i][j] = 0
                    q.append((i, j))

        while q:
            r, c = q.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if 0 <= nr < m and 0 <= nc < n:
                    if grid[nr][nc] == 0 and fire[nr][nc] == INF:
                        fire[nr][nc] = fire[r][c] + 1
                        q.append((nr, nc))

        def canReach(wait):
            if wait >= fire[0][0]:
                return False

            visited = [[False] * n for _ in range(m)]
            visited[0][0] = True

            q = deque([(0, 0, wait)])

            while q:
                r, c, time = q.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    nt = time + 1

                    if not (0 <= nr < m and 0 <= nc < n):
                        continue

                    if grid[nr][nc] != 0 or visited[nr][nc]:
                        continue

                    if (nr, nc) == (m - 1, n - 1):
                        if nt <= fire[nr][nc]:
                            return True
                        continue

                    if nt < fire[nr][nc]:
                        visited[nr][nc] = True
                        q.append((nr, nc, nt))

            return False

        if not canReach(0):
            return -1

        if canReach(INF):
            return INF

        left, right = 0, INF
        ans = 0

        while left <= right:
            mid = (left + right) // 2

            if canReach(mid):
                ans = mid
                left = mid + 1
            else:
                right = mid - 1

        return ans
