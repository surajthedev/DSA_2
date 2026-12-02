# There are n uniquely-sized sticks whose lengths are integers from 1 to n. You want to arrange the sticks such that exactly k sticks are visible from the left. A stick is visible from the left if there are no longer sticks to the left of it.

# For example, if the sticks are arranged [1,3,2,5,4], then the sticks with lengths 1, 3, and 5 are visible from the left.
# Given n and k, return the number of such arrangements. Since the answer may be large, return it modulo 109 + 7.



# Example 1:

# Input: n = 3, k = 2
# Output: 3
# Explanation: [1,3,2], [2,3,1], and [2,1,3] are the only arrangements such that exactly 2 sticks are visible.
# The visible sticks are underlined.
# Example 2:

# Input: n = 5, k = 5
# Output: 1
# Explanation: [1,2,3,4,5] is the only arrangement such that all 5 sticks are visible.
# The visible sticks are underlined.
# Example 3:

# Input: n = 20, k = 11
# Output: 647427950
# Explanation: There are 647427950 (mod 109 + 7) ways to rearrange the sticks such that exactly 11 sticks are visible.


# Constraints:

# 1 <= n <= 1000
# 1 <= k <= n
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
#
#
# ### 1. Brute Force Approach (Recursive + Memoization)

python

```python
class Solution:
    def rearrangeSticks(self, n: int, k: int) -> int:
        MOD = 10**9 + 7

        from functools import lru_cache

        @lru_cache(None)
        def solve(n, k):
            if n == 0 and k == 0:
                return 1

            if n == 0 or k == 0 or k > n:
                return 0

            # Largest stick visible
            visible = solve(n - 1, k - 1)

            # Largest stick not visible
            not_visible = (n - 1) * solve(n - 1, k)

            return (visible + not_visible) % MOD

        return solve(n, k)
```

### 2. Optimal Approach (Bottom-Up Dynamic Programming)

python

```python
class Solution:
    def rearrangeSticks(self, n: int, k: int) -> int:
        MOD = 10**9 + 7

        dp = [[0] * (k + 1) for _ in range(n + 1)]

        dp[0][0] = 1

        for i in range(1, n + 1):
            for j in range(1, min(i, k) + 1):
                dp[i][j] = (
                    dp[i - 1][j - 1] +
                    (i - 1) * dp[i - 1][j]
                ) % MOD

        return dp[n][k]
```

### 3. Space Optimized Approach

python

```python
class Solution:
    def rearrangeSticks(self, n: int, k: int) -> int:
        MOD = 10**9 + 7

        dp = [0] * (k + 1)
        dp[0] = 1

        for i in range(1, n + 1):
            for j in range(min(i, k), 0, -1):
                dp[j] = (
                    dp[j - 1] + (i - 1) * dp[j]
                ) % MOD

            dp[0] = 0

        return dp[k]
```
