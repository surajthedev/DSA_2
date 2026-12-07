# You are given two integers m and n. Consider an m x n grid where each cell is initially white. You can paint each cell red, green, or blue. All cells must be painted.

# Return the number of ways to color the grid with no two adjacent cells having the same color. Since the answer can be very large, return it modulo 109 + 7.



# Example 1:


# Input: m = 1, n = 1
# Output: 3
# Explanation: The three possible colorings are shown in the image above.
# Example 2:


# Input: m = 1, n = 2
# Output: 6
# Explanation: The six possible colorings are shown in the image above.
# Example 3:

# Input: m = 5, n = 5
# Output: 580986


# Constraints:

# 1 <= m <= 5
# 1 <= n <= 1000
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
#
#
# ### 1. Brute Force – Python (Backtracking)

python

```python

class Solution:
    def colorTheGrid(self, m: int, n: int) -> int:
        MOD = 10**9 + 7
        ans = 0
        grid = [[0] * n for _ in range(m)]

        def backtrack(r, c):
            nonlocal ans

            if r == m:
                c += 1
                r = 0

            if c == n:
                ans += 1
                return

            for color in range(1, 4):
                if r > 0 and grid[r - 1][c] == color:
                    continue

                if c > 0 and grid[r][c - 1] == color:
                    continue

                grid[r][c] = color
                backtrack(r + 1, c)
                grid[r][c] = 0

        backtrack(0, 0)
        return ans % MOD
```

Time Complexity: O(3^(mn)) Space Complexity: O(mn)

### 2. Optimal – Dynamic Programming + Bitmask

Optimalpython

```python

class Solution:
    def colorTheGrid(self, m: int, n: int) -> int:
        MOD = 10**9 + 7

        states = []

        def generate(pos, mask, last):
            if pos == m:
                states.append(mask)
                return

            for color in range(3):
                if color != last:
                    generate(pos + 1, mask * 3 + color, color)

        generate(0, 0, -1)

        k = len(states)
        dp = [1] * k

        valid = [[] for _ in range(k)]

        for i in range(k):
            for j in range(k):
                a, b = states[i], states[j]
                ok = True

                for _ in range(m):
                    if a % 3 == b % 3:
                        ok = False
                        break
                    a //= 3
                    b //= 3

                if ok:
                    valid[i].append(j)

        for _ in range(1, n):
            ndp = [0] * k

            for i in range(k):
                for j in valid[i]:
                    ndp[i] = (ndp[i] + dp[j]) % MOD

            dp = ndp

        return sum(dp) % MOD
```

Time Complexity: O(n × k² × m), where k is the number of valid column states (at most 48).

Space Complexity: O(k²)
