# A peak element in a 2D grid is an element that is strictly greater than all of its adjacent neighbors to the left, right, top, and bottom.

# Given a 0-indexed m x n matrix mat where no two adjacent cells are equal, find any peak element mat[i][j] and return the length 2 array [i,j].

# You may assume that the entire matrix is surrounded by an outer perimeter with the value -1 in each cell.

# You must write an algorithm that runs in O(m log(n)) or O(n log(m)) time.



# Example 1:



# Input: mat = [[1,4],[3,2]]
# Output: [0,1]
# Explanation: Both 3 and 4 are peak elements so [1,0] and [0,1] are both acceptable answers.
# Example 2:



# Input: mat = [[10,20,15],[21,30,14],[7,16,32]]
# Output: [1,1]
# Explanation: Both 30 and 32 are peak elements so [1,1] and [2,2] are both acceptable answers.


# Constraints:

# m == mat.length
# n == mat[i].length
# 1 <= m, n <= 500
# 1 <= mat[i][j] <= 105
# No two adjacent cells are equal.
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
    def findPeakGrid(self, mat):
        m, n = len(mat), len(mat[0])

        for i in range(m):
            for j in range(n):
                top = mat[i-1][j] if i > 0 else -1
                bottom = mat[i+1][j] if i < m-1 else -1
                left = mat[i][j-1] if j > 0 else -1
                right = mat[i][j+1] if j < n-1 else -1

                if mat[i][j] > max(top, bottom, left, right):
                    return [i, j]

        return [-1, -1]
```

### 2. Optimal Approach (Binary Search on Columns)

python

```python

class Solution:
    def findPeakGrid(self, mat):
        m, n = len(mat), len(mat[0])

        left, right = 0, n - 1

        while left <= right:
            mid = (left + right) // 2

            max_row = 0

            for i in range(m):
                if mat[i][mid] > mat[max_row][mid]:
                    max_row = i

            curr = mat[max_row][mid]

            left_val = mat[max_row][mid-1] if mid > 0 else -1
            right_val = mat[max_row][mid+1] if mid < n-1 else -1

            if curr > left_val and curr > right_val:
                return [max_row, mid]

            elif left_val > curr:
                right = mid - 1

            else:
                left = mid + 1

        return [-1, -1]
```

Complexity:

- Brute Force: `O(m * n)`
- Optimal: `O(m * log(n))`
- Auxiliary Space: `O(1)`
