# There is a country of n cities numbered from 0 to n - 1. In this country, there is a road connecting every pair of cities.

# There are m friends numbered from 0 to m - 1 who are traveling through the country. Each one of them will take a path consisting of some cities. Each path is represented by an integer array that contains the visited cities in order. The path may contain a city more than once, but the same city will not be listed consecutively.

# Given an integer n and a 2D integer array paths where paths[i] is an integer array representing the path of the ith friend, return the length of the longest common subpath that is shared by every friend's path, or 0 if there is no common subpath at all.

# A subpath of a path is a contiguous sequence of cities within that path.



# Example 1:

# Input: n = 5, paths = [[0,1,2,3,4],
#                        [2,3,4],
#                        [4,0,1,2,3]]
# Output: 2
# Explanation: The longest common subpath is [2,3].
# Example 2:

# Input: n = 3, paths = [[0],[1],[2]]
# Output: 0
# Explanation: There is no common subpath shared by the three paths.
# Example 3:

# Input: n = 5, paths = [[0,1,2,3,4],
#                        [4,3,2,1,0]]
# Output: 1
# Explanation: The possible longest common subpaths are [0], [1], [2], [3], and [4]. All have a length of 1.


# Constraints:

# 1 <= n <= 105
# m == paths.length
# 2 <= m <= 105
# sum(paths[i].length) <= 105
# 0 <= paths[i][j] < n
# The same city is not listed multiple times consecutively in paths[i].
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
    def longestCommonSubpath(self, n: int, paths: List[List[int]]) -> int:
        shortest = min(paths, key=len)

        for length in range(len(shortest), 0, -1):
            common = set(
                tuple(shortest[i:i + length])
                for i in range(len(shortest) - length + 1)
            )

            for path in paths:
                current = set(
                    tuple(path[i:i + length])
                    for i in range(len(path) - length + 1)
                )

                common &= current

                if not common:
                    break

            if common:
                return length

        return 0
```

### 2. Optimal Approach (Binary Search + Double Rolling Hash)

python

```python
class Solution:
    def longestCommonSubpath(self, n: int, paths: List[List[int]]) -> int:
        MOD1 = 10**9 + 7
        MOD2 = 10**9 + 9
        BASE = 100003

        paths.sort(key=len)

        def check(length):
            if length == 0:
                return True

            power1 = pow(BASE, length, MOD1)
            power2 = pow(BASE, length, MOD2)

            common = set()

            path = paths[0]
            h1 = h2 = 0

            for i in range(length):
                h1 = (h1 * BASE + path[i] + 1) % MOD1
                h2 = (h2 * BASE + path[i] + 1) % MOD2

            common.add((h1, h2))

            for i in range(length, len(path)):
                h1 = (h1 * BASE - (path[i - length] + 1) * power1 + path[i] + 1) % MOD1
                h2 = (h2 * BASE - (path[i - length] + 1) * power2 + path[i] + 1) % MOD2

                common.add((h1, h2))

            for path in paths[1:]:
                current = set()
                h1 = h2 = 0

                if len(path) < length:
                    return False

                for i in range(length):
                    h1 = (h1 * BASE + path[i] + 1) % MOD1
                    h2 = (h2 * BASE + path[i] + 1) % MOD2

                if (h1, h2) in common:
                    current.add((h1, h2))

                for i in range(length, len(path)):
                    h1 = (h1 * BASE - (path[i - length] + 1) * power1 + path[i] + 1) % MOD1
                    h2 = (h2 * BASE - (path[i - length] + 1) * power2 + path[i] + 1) % MOD2

                    if (h1, h2) in common:
                        current.add((h1, h2))

                common = current

                if not common:
                    return False

            return True

        left, right = 0, len(paths[0])

        while left < right:
            mid = (left + right + 1) // 2

            if check(mid):
                left = mid
            else:
                right = mid - 1

        return left
```

Complexity (Optimal):

- Time: `O(S log L)` expected, where `S` is total path length and `L` is the shortest path length.
- Space: `O(S)`
