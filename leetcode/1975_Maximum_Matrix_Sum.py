# You are given an n x n integer matrix. You can do the following operation any number of times:

# Choose any two adjacent elements of matrix and multiply each of them by -1.
# Two elements are considered adjacent if and only if they share a border.

# Your goal is to maximize the summation of the matrix's elements. Return the maximum sum of the matrix's elements using the operation mentioned above.



# Example 1:


# Input: matrix = [[1,-1],[-1,1]]
# Output: 4
# Explanation: We can follow the following steps to reach sum equals 4:
# - Multiply the 2 elements in the first row by -1.
# - Multiply the 2 elements in the first column by -1.
# Example 2:


# Input: matrix = [[1,2,3],[-1,-2,-3],[1,2,3]]
# Output: 16
# Explanation: We can follow the following step to reach sum equals 16:
# - Multiply the 2 last elements in the second row by -1.


# Constraints:

# n == matrix.length == matrix[i].length
# 2 <= n <= 250
# -105 <= matrix[i][j] <= 105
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
# ### 1. Brute Force Approach

python

```python

class Solution:
    def maxMatrixSum(self, matrix: List[List[int]]) -> int:
        total = 0
        negatives = 0
        min_val = float('inf')

        for row in matrix:
            for num in row:
                total += abs(num)

                if num < 0:
                    negatives += 1

                min_val = min(min_val, abs(num))

        if negatives % 2 == 1:
            total -= 2 * min_val

        return total
```

### 2. Optimal Approach

O(n²) Time O(1) Space

python

```python

class Solution:
    def maxMatrixSum(self, matrix: List[List[int]]) -> int:
        total = 0
        negative = 0
        min_val = float('inf')

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                num = matrix[i][j]

                total += abs(num)

                if num < 0:
                    negative += 1

                min_val = min(min_val, abs(num))

        if negative % 2:
            total -= 2 * min_val

        return total
```
