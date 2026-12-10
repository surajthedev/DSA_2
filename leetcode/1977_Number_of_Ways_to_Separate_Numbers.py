# You wrote down many positive integers in a string called num. However, you realized that you forgot to add commas to separate the different numbers. You remember that the list of integers was non-decreasing and that no integer had leading zeros.

# Return the number of possible lists of integers that you could have written down to get the string num. Since the answer may be large, return it modulo 109 + 7.



# Example 1:

# Input: num = "327"
# Output: 2
# Explanation: You could have written down the numbers:
# 3, 27
# 327
# Example 2:

# Input: num = "094"
# Output: 0
# Explanation: No numbers can have leading zeros and all numbers must be positive.
# Example 3:

# Input: num = "0"
# Output: 0
# Explanation: No numbers can have leading zeros and all numbers must be positive.


# Constraints:

# 1 <= num.length <= 3500
# num consists of digits '0' through '9'.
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

Exponential without optimizationpython

```python

from functools import lru_cache

class Solution:
    def numberOfCombinations(self, num: str) -> int:
        MOD = 10**9 + 7
        n = len(num)

        if num[0] == '0':
            return 0

        @lru_cache(None)
        def dfs(index, prev):
            if index == n:
                return 1

            if num[index] == '0':
                return 0

            ans = 0

            for end in range(index + 1, n + 1):
                curr = num[index:end]

                if prev is None or (
                    len(curr) > len(prev) or
                    (len(curr) == len(prev) and curr >= prev)
                ):
                    ans = (ans + dfs(end, curr)) % MOD

            return ans

        return dfs(0, None)
```

### 2. Optimal Approach (DP + LCP)

O(n²) Time O(n²) Space

python

```python

class Solution:
    def numberOfCombinations(self, num: str) -> int:
        MOD = 10**9 + 7
        n = len(num)

        if num[0] == '0':
            return 0

        lcp = [[0] * (n + 1) for _ in range(n + 1)]

        for i in range(n - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if num[i] == num[j]:
                    lcp[i][j] = lcp[i + 1][j + 1] + 1

        dp = [[0] * (n + 1) for _ in range(n + 1)]

        for i in range(n):
            dp[i][0] = 1

        for i in range(1, n + 1):
            if num[i - 1] == '0':
                continue

            for length in range(1, i + 1):
                start = i - length

                dp[i][length] = dp[start][length - 1]

                if start - length >= 0:
                    common = lcp[start - length][start]
                    if common < length and num[start - length + common] > num[start + common]:
                        dp[i][length] = (
                            dp[i][length] - dp[start][length] + MOD
                        ) % MOD

        return sum(dp[n]) % MOD
```
