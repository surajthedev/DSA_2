# You are given an m x n matrix of characters boxGrid representing a side-view of a box. Each cell of the box is one of the following:

# A stone '#'
# A stationary obstacle '*'
# Empty '.'
# The box is rotated 90 degrees clockwise, causing some of the stones to fall due to gravity. Each stone falls down until it lands on an obstacle, another stone, or the bottom of the box. Gravity does not affect the obstacles' positions, and the inertia from the box's rotation does not affect the stones' horizontal positions.

# It is guaranteed that each stone in boxGrid rests on an obstacle, another stone, or the bottom of the box.

# Return an n x m matrix representing the box after the rotation described above.



# Example 1:



# Input: boxGrid = [["#",".","#"]]
# Output: [["."],
#          ["#"],
#          ["#"]]
# Example 2:



# Input: boxGrid = [["#",".","*","."],
#               ["#","#","*","."]]
# Output: [["#","."],
#          ["#","#"],
#          ["*","*"],
#          [".","."]]
# Example 3:



# Input: boxGrid = [["#","#","*",".","*","."],
#               ["#","#","#","*",".","."],
#               ["#","#","#",".","#","."]]
# Output: [[".","#","#"],
#          [".","#","#"],
#          ["#","#","*"],
#          ["#","*","."],
#          ["#",".","*"],
#          ["#",".","."]]


# Constraints:

# m == boxGrid.length
# n == boxGrid[i].length
# 1 <= m, n <= 500
# boxGrid[i][j] is either '#', '*', or '.'.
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
#
#
# Brute force:
class Solution:
    def rotateTheBox(self, boxGrid: list[list[str]]) -> list[list[str]]:
        m, n = len(boxGrid), len(boxGrid[0])

        # Rotate 90 degrees clockwise
        rotated = [['.'] * m for _ in range(n)]

        for i in range(m):
            for j in range(n):
                rotated[j][m - 1 - i] = boxGrid[i][j]

        # Apply gravity column-wise
        for j in range(m):
            for i in range(n - 1, -1, -1):
                if rotated[i][j] == '#':
                    k = i
                    while k + 1 < n and rotated[k + 1][j] == '.':
                        rotated[k][j] = '.'
                        rotated[k + 1][j] = '#'
                        k += 1

        return rotated





    # Optimal:
        class Solution:
            def rotateTheBox(self, boxGrid: list[list[str]]) -> list[list[str]]:
                m, n = len(boxGrid), len(boxGrid[0])

                # Rotate 90 degrees clockwise
                rotated = [['.'] * m for _ in range(n)]

                for i in range(m):
                    for j in range(n):
                        rotated[j][m - 1 - i] = boxGrid[i][j]

                # Compact stones in each column using write pointer
                for j in range(m):
                    write = n - 1

                    for i in range(n - 1, -1, -1):
                        if rotated[i][j] == '*':
                            write = i - 1
                        elif rotated[i][j] == '#':
                            rotated[i][j] = '.'
                            rotated[write][j] = '#'
                            write -= 1

                return rotated
