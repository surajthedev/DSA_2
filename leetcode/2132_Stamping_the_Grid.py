#
# You are given an m x n binary matrix grid where each cell is either 0 (empty) or 1 (occupied).

# You are then given stamps of size stampHeight x stampWidth. We want to fit the stamps such that they follow the given restrictions and requirements:

# Cover all the empty cells.
# Do not cover any of the occupied cells.
# We can put as many stamps as we want.
# Stamps can overlap with each other.
# Stamps are not allowed to be rotated.
# Stamps must stay completely inside the grid.
# Return true if it is possible to fit the stamps while following the given restrictions and requirements. Otherwise, return false.



# Example 1:


# Input: grid = [[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0],[1,0,0,0]], stampHeight = 4, stampWidth = 3
# Output: true
# Explanation: We have two overlapping stamps (labeled 1 and 2 in the image) that are able to cover all the empty cells.
# Example 2:


# Input: grid = [[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]], stampHeight = 2, stampWidth = 2
# Output: false
# Explanation: There is no way to fit the stamps onto all the empty cells without the stamps going outside the grid.


# Constraints:

# m == grid.length
# n == grid[r].length
# 1 <= m, n <= 105
# 1 <= m * n <= 2 * 105
# grid[r][c] is either 0 or 1.
# 1 <= stampHeight, stampWidth <= 105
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
# Brute Force — O(m × n × stampHeight × stampWidth)

python

class Solution:
    def possibleToStamp(self, grid: List[List[int]], stampHeight: int, stampWidth: int) -> bool:
        m, n = len(grid), len(grid[0])

        covered = [[0] * n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                if i + stampHeight > m or j + stampWidth > n:
                    continue

                valid = True

                for r in range(i, i + stampHeight):
                    for c in range(j, j + stampWidth):
                        if grid[r][c] == 1:
                            valid = False
                            break
                    if not valid:
                        break

                if valid:
                    for r in range(i, i + stampHeight):
                        for c in range(j, j + stampWidth):
                            covered[r][c] = 1

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0 and covered[i][j] == 0:
                    return False

        return True

Optimal — O(m × n) Time, O(m × n) Space

python

class Solution:
    def possibleToStamp(self, grid: List[List[int]], stampHeight: int, stampWidth: int) -> bool:
        m, n = len(grid), len(grid[0])

        prefix = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(m):
            for j in range(n):
                prefix[i + 1][j + 1] = (
                    grid[i][j]
                    + prefix[i][j + 1]
                    + prefix[i + 1][j]
                    - prefix[i][j]
                )

        diff = [[0] * (n + 1) for _ in range(m + 1)]

        for i in range(m - stampHeight + 1):
            for j in range(n - stampWidth + 1):
                r, c = i + stampHeight, j + stampWidth

                total = (
                    prefix[r][c]
                    - prefix[i][c]
                    - prefix[r][j]
                    + prefix[i][j]
                )

                if total == 0:
                    diff[i][j] += 1
                    diff[r][j] -= 1
                    diff[i][c] -= 1
                    diff[r][c] += 1

        for i in range(m):
            for j in range(n):
                if i > 0:
                    diff[i][j] += diff[i - 1][j]

                if j > 0:
                    diff[i][j] += diff[i][j - 1]

                if i > 0 and j > 0:
                    diff[i][j] -= diff[i - 1][j - 1]

                if grid[i][j] == 0 and diff[i][j] == 0:
                    return False

        return True
