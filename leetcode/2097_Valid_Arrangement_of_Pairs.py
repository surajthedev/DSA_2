# You are given a 0-indexed 2D integer array pairs where pairs[i] = [starti, endi]. An arrangement of pairs is valid if for every index i where 1 <= i < pairs.length, we have endi-1 == starti.

# Return any valid arrangement of pairs.

# Note: The inputs will be generated such that there exists a valid arrangement of pairs.



# Example 1:

# Input: pairs = [[5,1],[4,5],[11,9],[9,4]]
# Output: [[11,9],[9,4],[4,5],[5,1]]
# Explanation:
# This is a valid arrangement since endi-1 always equals starti.
# end0 = 9 == 9 = start1
# end1 = 4 == 4 = start2
# end2 = 5 == 5 = start3
# Example 2:

# Input: pairs = [[1,3],[3,2],[2,1]]
# Output: [[1,3],[3,2],[2,1]]
# Explanation:
# This is a valid arrangement since endi-1 always equals starti.
# end0 = 3 == 3 = start1
# end1 = 2 == 2 = start2
# The arrangements [[2,1],[1,3],[3,2]] and [[3,2],[2,1],[1,3]] are also valid.
# Example 3:

# Input: pairs = [[1,2],[1,3],[2,1]]
# Output: [[1,2],[2,1],[1,3]]
# Explanation:
# This is a valid arrangement since endi-1 always equals starti.
# end0 = 2 == 2 = start1
# end1 = 1 == 1 = start2


# Constraints:

# 1 <= pairs.length <= 105
# pairs[i].length == 2
# 0 <= starti, endi <= 109
# starti != endi
# No two pairs are exactly the same.
# There exists a valid arrangement of pairs.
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
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        n = len(pairs)
        used = [False] * n
        ans = []

        def backtrack(index):
            if index == n:
                return True

            for i in range(n):
                if not used[i]:
                    if index == 0 or ans[-1][1] == pairs[i][0]:
                        used[i] = True
                        ans.append(pairs[i])

                        if backtrack(index + 1):
                            return True

                        ans.pop()
                        used[i] = False

            return False

        backtrack(0)
        return ans
```

### 2. Optimal Approach (Hierholzer's Algorithm)

python

```python
from collections import defaultdict, Counter

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = defaultdict(list)
        indegree = Counter()
        outdegree = Counter()

        for u, v in pairs:
            graph[u].append(v)
            outdegree[u] += 1
            indegree[v] += 1

        start = pairs[0][0]

        for node in outdegree:
            if outdegree[node] - indegree[node] == 1:
                start = node
                break

        stack = [start]
        path = []

        while stack:
            node = stack[-1]

            if graph[node]:
                stack.append(graph[node].pop())
            else:
                path.append(stack.pop())

        path.reverse()

        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]
```

Complexity (Optimal):

- Time: `O(N)`
- Space: `O(N)`
