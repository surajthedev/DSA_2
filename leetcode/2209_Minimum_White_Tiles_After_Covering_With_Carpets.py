# You are given a 0-indexed binary string floor, which represents the colors of tiles on a floor:

# floor[i] = '0' denotes that the ith tile of the floor is colored black.
# On the other hand, floor[i] = '1' denotes that the ith tile of the floor is colored white.
# You are also given numCarpets and carpetLen. You have numCarpets black carpets, each of length carpetLen tiles. Cover the tiles with the given carpets such that the number of white tiles still visible is minimum. Carpets may overlap one another.

# Return the minimum number of white tiles still visible.



# Example 1:


# Input: floor = "10110101", numCarpets = 2, carpetLen = 2
# Output: 2
# Explanation:
# The figure above shows one way of covering the tiles with the carpets such that only 2 white tiles are visible.
# No other way of covering the tiles with the carpets can leave less than 2 white tiles visible.
# Example 2:


# Input: floor = "11111", numCarpets = 2, carpetLen = 3
# Output: 0
# Explanation:
# The figure above shows one way of covering the tiles with the carpets such that no white tiles are visible.
# Note that the carpets are able to overlap one another.


# Constraints:

# 1 <= carpetLen <= floor.length <= 1000
# floor[i] is either '0' or '1'.
# 1 <= numCarpets <= 1000




























1. Brute Force Approach (Recursive + Memoization)

python


from functools import lru_cache

class Solution:
    def minimumWhiteTiles(self, floor: str, numCarpets: int, carpetLen: int) -> int:
        n = len(floor)

        @lru_cache(None)
        def solve(i, carpets):
            if i >= n:
                return 0

            if carpets == 0:
                return floor[i:].count('1')

            # Leave current tile uncovered
            skip = int(floor[i] == '1') + solve(i + 1, carpets)

            # Cover current tile
            cover = solve(i + carpetLen, carpets - 1)

            return min(skip, cover)

        return solve(0, numCarpets)


Time Complexity: O(n × numCarpets)

Space Complexity: O(n × numCarpets)

2. Optimal Approach (Dynamic Programming – Tabulation)

python


class Solution:
    def minimumWhiteTiles(self, floor: str, numCarpets: int, carpetLen: int) -> int:
        n = len(floor)

        dp = [[0] * (n + 1) for _ in range(numCarpets + 1)]

        for i in range(n - 1, -1, -1):
            dp[0][i] = dp[0][i + 1] + (floor[i] == '1')

        for k in range(1, numCarpets + 1):
            for i in range(n - 1, -1, -1):
                skip = (floor[i] == '1') + dp[k][i + 1]

                cover = dp[k - 1][min(n, i + carpetLen)]

                dp[k][i] = min(skip, cover)

        return dp[numCarpets][0]


Time Complexity: O(n × numCarpets)

Space Complexity: O(n × numCarpets)
