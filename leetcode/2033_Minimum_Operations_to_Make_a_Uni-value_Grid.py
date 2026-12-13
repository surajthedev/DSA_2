# You are given a 2D integer grid of size m x n and an integer x.

# In one operation, you can add x to or subtract x from any element in the grid.

# A uni-value grid is a grid where all the elements of it are equal.

# Return the minimum number of operations to make the grid uni-value. If it is not possible, return -1.



# Example 1:


# Input: grid = [[2,4],[6,8]], x = 2
# Output: 4
# Explanation: We can make every element equal to 4 by doing the following:
# - Add x to 2 once.
# - Subtract x from 6 once.
# - Subtract x from 8 twice.
# A total of 4 operations were used.
# Example 2:


# Input: grid = [[1,5],[2,3]], x = 1
# Output: 5
# Explanation: We can make every element equal to 3.
# Example 3:


# Input: grid = [[1,2],[3,4]], x = 2
# Output: -1
# Explanation: It is impossible to make every element equal.


# Constraints:

# m == grid.length
# n == grid[i].length
# 1 <= m, n <= 105
# 1 <= m * n <= 105
# 1 <= x, grid[i][j] <= 104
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
# 1. Brute Force Approach

python

class Solution:
    def minOperations(self, grid: List[List[int]], x: int) -> int:
        arr = []

        for row in grid:
            arr.extend(row)

        if any((num - arr[0]) % x != 0 for num in arr):
            return -1

        ans = float('inf')

        for target in arr:
            operations = 0

            for num in arr:
                operations += abs(num - target) // x

            ans = min(ans, operations)

        return ans

Time Complexity: O(N²)

2. Optimal Approach (Sorting + Median)

python

class Solution:
    def minOperations(self, grid: List[List[int]], x: int) -> int:
        arr = []

        for row in grid:
            arr.extend(row)

        for num in arr:
            if (num - arr[0]) % x != 0:
                return -1

        arr.sort()

        median = arr[len(arr) // 2]

        ans = 0

        for num in arr:
            ans += abs(num - median) // x

        return ans

Complexity:

Approach | Time | Space
Brute Force | O(N²) | O(N)
Optimal | O(N log N) | O(N)

N = m * n
