# You are given a 2D integer array grid of size m x n, where each cell contains a positive integer.

# A cornered path is defined as a set of adjacent cells with at most one turn. More specifically, the path should exclusively move either horizontally or vertically up to the turn (if there is one), without returning to a previously visited cell. After the turn, the path will then move exclusively in the alternate direction: move vertically if it moved horizontally, and vice versa, also without returning to a previously visited cell.

# The product of a path is defined as the product of all the values in the path.

# Return the maximum number of trailing zeros in the product of a cornered path found in grid.

# Note:

# Horizontal movement means moving in either the left or right direction.
# Vertical movement means moving in either the up or down direction.


# Example 1:


# Input: grid = [[23,17,15,3,20],[8,1,20,27,11],[9,4,6,2,21],[40,9,1,10,6],[22,7,4,5,3]]
# Output: 3
# Explanation: The grid on the left shows a valid cornered path.
# It has a product of 15 * 20 * 6 * 1 * 10 = 18000 which has 3 trailing zeros.
# It can be shown that this is the maximum trailing zeros in the product of a cornered path.

# The grid in the middle is not a cornered path as it has more than one turn.
# The grid on the right is not a cornered path as it requires a return to a previously visited cell.
# Example 2:


# Input: grid = [[4,3,2],[7,6,1],[8,8,8]]
# Output: 0
# Explanation: The grid is shown in the figure above.
# There are no cornered paths in the grid that result in a product with a trailing zero.


# Constraints:

# m == grid.length
# n == grid[i].length
# 1 <= m, n <= 105
# 1 <= m * n <= 105
# 1 <= grid[i][j] <= 1000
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
#
#
# Brute Force Solution

python

class Solution:
    def maxTrailingZeros(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(x):
            two = five = 0

            while x % 2 == 0:
                two += 1
                x //= 2

            while x % 5 == 0:
                five += 1
                x //= 5

            return two, five

        ans = 0

        for i in range(m):
            for j in range(n):
                for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    for tx, ty in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                        if dx * tx + dy * ty != 0:
                            continue

                        two = five = 0
                        x, y = i, j

                        while 0 <= x < m and 0 <= y < n:
                            a, b = count(grid[x][y])
                            two += a
                            five += b
                            ans = max(ans, min(two, five))
                            x += dx
                            y += dy

        return ans

Optimal Solution

python

class Solution:
    def maxTrailingZeros(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        two = [[0] * n for _ in range(m)]
        five = [[0] * n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                x = grid[i][j]

                while x % 2 == 0:
                    two[i][j] += 1
                    x //= 2

                while x % 5 == 0:
                    five[i][j] += 1
                    x //= 5

        row2 = [[0] * (n + 1) for _ in range(m)]
        row5 = [[0] * (n + 1) for _ in range(m)]

        col2 = [[0] * n for _ in range(m + 1)]
        col5 = [[0] * n for _ in range(m + 1)]

        for i in range(m):
            for j in range(n):
                row2[i][j + 1] = row2[i][j] + two[i][j]
                row5[i][j + 1] = row5[i][j] + five[i][j]

                col2[i + 1][j] = col2[i][j] + two[i][j]
                col5[i + 1][j] = col5[i][j] + five[i][j]

        ans = 0

        for i in range(m):
            for j in range(n):
                left2 = row2[i][j + 1]
                left5 = row5[i][j + 1]

                right2 = row2[i][n] - row2[i][j]
                right5 = row5[i][n] - row5[i][j]

                up2 = col2[i + 1][j]
                up5 = col5[i + 1][j]

                down2 = col2[m][j] - col2[i][j]
                down5 = col5[m][j] - col5[i][j]

                ans = max(
                    ans,
                    min(left2 + up2 - two[i][j],
                        left5 + up5 - five[i][j]),

                    min(left2 + down2 - two[i][j],
                        left5 + down5 - five[i][j]),

                    min(right2 + up2 - two[i][j],
                        right5 + up5 - five[i][j]),

                    min(right2 + down2 - two[i][j],
                        right5 + down5 - five[i][j])
                )

        return ans
