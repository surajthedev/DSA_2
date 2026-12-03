# Given two n x n binary matrices mat and target, return true if it is possible to make mat equal to target by rotating mat in 90-degree increments, or false otherwise.



# Example 1:


# Input: mat = [[0,1],[1,0]], target = [[1,0],[0,1]]
# Output: true
# Explanation: We can rotate mat 90 degrees clockwise to make mat equal target.
# Example 2:


# Input: mat = [[0,1],[1,1]], target = [[1,0],[0,1]]
# Output: false
# Explanation: It is impossible to make mat equal to target by rotating mat.
# Example 3:


# Input: mat = [[0,0,0],[0,1,0],[1,1,1]], target = [[1,1,1],[0,1,0],[0,0,0]]
# Output: true
# Explanation: We can rotate mat 90 degrees clockwise two times to make mat equal target.


# Constraints:

# n == mat.length == target.length
# n == mat[i].length == target[i].length
# 1 <= n <= 10
# mat[i][j] and target[i][j] are either 0 or 1.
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
# ### 1. Brute Force Approach

python

```python

class Solution:
    def findRotation(self, mat, target):
        n = len(mat)

        for _ in range(4):
            if mat == target:
                return True

            rotated = [[0] * n for _ in range(n)]

            for i in range(n):
                for j in range(n):
                    rotated[j][n - 1 - i] = mat[i][j]

            mat = rotated

        return False
```

### 2. Optimal Approach

python

```python

class Solution:
    def findRotation(self, mat, target):
        n = len(mat)

        for rotation in range(4):
            match = True

            for i in range(n):
                for j in range(n):
                    if rotation == 0:
                        x, y = i, j
                    elif rotation == 1:
                        x, y = n - 1 - j, i
                    elif rotation == 2:
                        x, y = n - 1 - i, n - 1 - j
                    else:
                        x, y = j, n - 1 - i

                    if mat[x][y] != target[i][j]:
                        match = False
                        break

                if not match:
                    break

            if match:
                return True

        return False
```
