# There is a directed graph of n colored nodes and m edges. The nodes are numbered from 0 to n - 1.

# You are given a string colors where colors[i] is a lowercase English letter representing the color of the ith node in this graph (0-indexed). You are also given a 2D array edges where edges[j] = [aj, bj] indicates that there is a directed edge from node aj to node bj.

# A valid path in the graph is a sequence of nodes x1 -> x2 -> x3 -> ... -> xk such that there is a directed edge from xi to xi+1 for every 1 <= i < k. The color value of the path is the number of nodes that are colored the most frequently occurring color along that path.

# Return the largest color value of any valid path in the given graph, or -1 if the graph contains a cycle.



# Example 1:



# Input: colors = "abaca", edges = [[0,1],[0,2],[2,3],[3,4]]
# Output: 3
# Explanation: The path 0 -> 2 -> 3 -> 4 contains 3 nodes that are colored "a" (red in the above image).
# Example 2:



# Input: colors = "a", edges = [[0,0]]
# Output: -1
# Explanation: There is a cycle from 0 to 0.


# Constraints:

# n == colors.length
# m == edges.length
# 1 <= n <= 105
# 0 <= m <= 105
# colors consists of lowercase English letters.
# 0 <= aj, bj < n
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
# ### **Brute Force**

```
from collections import defaultdict

class Solution:
    def largestPathValue(self, colors: str, edges: list[list[int]]) -> int:
        n = len(colors)
        graph = defaultdict(list)

        for u, v in edges:
            graph[u].append(v)

        ans = 0

        def dfs(node, path, visited):
            nonlocal ans

            if node in visited:
                return -1

            visited.add(node)
            path[colors[node]] += 1
            ans = max(ans, max(path.values()))

            for nei in graph[node]:
                if dfs(nei, path, visited) == -1:
                    return -1

            path[colors[node]] -= 1
            visited.remove(node)
            return ans

        for i in range(n):
            result = dfs(i, defaultdict(int), set())
            if result == -1:
                return -1

        return ans```

### **Optimal (Topological Sort + DP)**

```
from collections import deque

class Solution:
    def largestPathValue(self, colors: str, edges: list[list[int]]) -> int:
        n = len(colors)
        graph = [[] for _ in range(n)]
        indegree = [0] * n

        for u, v in edges:
            graph[u].append(v)
            indegree[v] += 1

        dp = [[0] * 26 for _ in range(n)]
        q = deque()

        for i in range(n):
            if indegree[i] == 0:
                q.append(i)
                dp[i][ord(colors[i]) - ord('a')] = 1

        ans = 0
        processed = 0

        while q:
            node = q.popleft()
            processed += 1

            ans = max(ans, max(dp[node]))

            for nei in graph[node]:
                for c in range(26):
                    dp[nei][c] = max(
                        dp[nei][c],
                        dp[node][c] + (1 if colors[nei] == chr(c + 97) else 0)
                    )

                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)

        if processed != n:
            return -1

        return ans```
