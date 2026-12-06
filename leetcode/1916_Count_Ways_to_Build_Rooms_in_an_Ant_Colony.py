# You are an ant tasked with adding n new rooms numbered 0 to n-1 to your colony. You are given the expansion plan as a 0-indexed integer array of length n, prevRoom, where prevRoom[i] indicates that you must build room prevRoom[i] before building room i, and these two rooms must be connected directly. Room 0 is already built, so prevRoom[0] = -1. The expansion plan is given such that once all the rooms are built, every room will be reachable from room 0.

# You can only build one room at a time, and you can travel freely between rooms you have already built only if they are connected. You can choose to build any room as long as its previous room is already built.

# Return the number of different orders you can build all the rooms in. Since the answer may be large, return it modulo 109 + 7.



# Example 1:


# Input: prevRoom = [-1,0,1]
# Output: 1
# Explanation: There is only one way to build the additional rooms: 0 → 1 → 2
# Example 2:


# Input: prevRoom = [-1,0,0,1,2]
# Output: 6
# Explanation:
# The 6 ways are:
# 0 → 1 → 3 → 2 → 4
# 0 → 2 → 4 → 1 → 3
# 0 → 1 → 2 → 3 → 4
# 0 → 1 → 2 → 4 → 3
# 0 → 2 → 1 → 3 → 4
# 0 → 2 → 1 → 4 → 3


# Constraints:

# n == prevRoom.length
# 2 <= n <= 105
# prevRoom[0] == -1
# 0 <= prevRoom[i] < n for all 1 <= i < n
# Every room is reachable from room 0 once all the rooms are built.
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
# ### 1. Brute Force Approach (Backtracking)

python

```python
class Solution:
    def waysToBuildRooms(self, prevRoom: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(prevRoom)

        children = [[] for _ in range(n)]
        for i in range(1, n):
            children[prevRoom[i]].append(i)

        ans = 0
        visited = [False] * n
        visited[0] = True

        def backtrack(built):
            nonlocal ans

            if built == n:
                ans += 1
                return

            for i in range(1, n):
                if not visited[i] and visited[prevRoom[i]]:
                    visited[i] = True
                    backtrack(built + 1)
                    visited[i] = False

        backtrack(1)
        return ans % MOD
```

Time: `O(N!)` (worst case) Space: `O(N)`

### 2. Optimal Approach (DFS + Combinatorics)

python

```python
class Solution:
    def waysToBuildRooms(self, prevRoom: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(prevRoom)

        children = [[] for _ in range(n)]

        for i in range(1, n):
            children[prevRoom[i]].append(i)

        fact = [1] * (n + 1)
        inv_fact = [1] * (n + 1)

        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i % MOD

        inv_fact[n] = pow(fact[n], MOD - 2, MOD)

        for i in range(n - 1, -1, -1):
            inv_fact[i] = inv_fact[i + 1] * (i + 1) % MOD

        size = [0] * n
        ways = [1] * n

        def dfs(node):
            total = 0
            result = 1

            for child in children[node]:
                dfs(child)

                result = result * ways[child] % MOD
                result = result * inv_fact[size[child]] % MOD

                total += size[child]

            size[node] = total + 1
            ways[node] = result * fact[total] % MOD

        dfs(0)

        return ways[0]
```

Time: `O(N)` Space: `O(N)`
