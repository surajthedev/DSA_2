# There are n piles of coins on a table. Each pile consists of a positive number of coins of assorted denominations.

# In one move, you can choose any coin on top of any pile, remove it, and add it to your wallet.

# Given a list piles, where piles[i] is a list of integers denoting the composition of the ith pile from top to bottom, and a positive integer k, return the maximum total value of coins you can have in your wallet if you choose exactly k coins optimally.



# Example 1:


# Input: piles = [[1,100,3],[7,8,9]], k = 2
# Output: 101
# Explanation:
# The above diagram shows the different ways we can choose k coins.
# The maximum total we can obtain is 101.
# Example 2:

# Input: piles = [[100],[100],[100],[100],[100],[100],[1,1,1,1,1,1,700]], k = 7
# Output: 706
# Explanation:
# The maximum total can be obtained if we choose all coins from the last pile.


# Constraints:

# n == piles.length
# 1 <= n <= 1000
# 1 <= piles[i][j] <= 105
# 1 <= k <= sum(piles[i].length) <= 2000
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
# 1. Brute Force Approach (Recursive + Memoization)

python


from functools import lru_cache
from typing import List

class Solution:
    def maxValueOfCoins(self, piles: List[List[int]], k: int) -> int:
        n = len(piles)

        prefix = []
        for pile in piles:
            temp = [0]
            for coin in pile:
                temp.append(temp[-1] + coin)
            prefix.append(temp)

        @lru_cache(None)
        def solve(i, remaining):
            if remaining == 0:
                return 0

            if i == n:
                return float('-inf')

            ans = float('-inf')

            for take in range(min(len(piles[i]), remaining) + 1):
                ans = max(
                    ans,
                    prefix[i][take] + solve(i + 1, remaining - take)
                )

            return ans

        return solve(0, k)


Time Complexity: O(n × k × m)

Space Complexity: O(n × k)

2. Optimal Approach (Dynamic Programming – Tabulation)

python


from typing import List

class Solution:
    def maxValueOfCoins(self, piles: List[List[int]], k: int) -> int:
        dp = [0] * (k + 1)

        for pile in piles:
            prefix = [0]

            for coin in pile:
                prefix.append(prefix[-1] + coin)

            for j in range(k, 0, -1):
                for take in range(1, min(len(pile), j) + 1):
                    dp[j] = max(
                        dp[j],
                        dp[j - take] + prefix[take]
                    )

        return dp[k]


Time Complexity: O(n × k × m) worst case, where m is the maximum pile size.

Space Complexity: O(k + m)
