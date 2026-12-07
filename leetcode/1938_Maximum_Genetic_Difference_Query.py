# There is a rooted tree consisting of n nodes numbered 0 to n - 1. Each node's number denotes its unique genetic value (i.e. the genetic value of node x is x). The genetic difference between two genetic values is defined as the bitwise-XOR of their values. You are given the integer array parents, where parents[i] is the parent for node i. If node x is the root of the tree, then parents[x] == -1.

# You are also given the array queries where queries[i] = [nodei, vali]. For each query i, find the maximum genetic difference between vali and pi, where pi is the genetic value of any node that is on the path between nodei and the root (including nodei and the root). More formally, you want to maximize vali XOR pi.

# Return an array ans where ans[i] is the answer to the ith query.



# Example 1:


# Input: parents = [-1,0,1,1], queries = [[0,2],[3,2],[2,5]]
# Output: [2,3,7]
# Explanation: The queries are processed as follows:
# - [0,2]: The node with the maximum genetic difference is 0, with a difference of 2 XOR 0 = 2.
# - [3,2]: The node with the maximum genetic difference is 1, with a difference of 2 XOR 1 = 3.
# - [2,5]: The node with the maximum genetic difference is 2, with a difference of 5 XOR 2 = 7.
# Example 2:


# Input: parents = [3,7,-1,2,0,7,0,2], queries = [[4,6],[1,15],[0,5]]
# Output: [6,14,7]
# Explanation: The queries are processed as follows:
# - [4,6]: The node with the maximum genetic difference is 0, with a difference of 6 XOR 0 = 6.
# - [1,15]: The node with the maximum genetic difference is 1, with a difference of 15 XOR 1 = 14.
# - [0,5]: The node with the maximum genetic difference is 2, with a difference of 5 XOR 2 = 7.


# Constraints:

# 2 <= parents.length <= 105
# 0 <= parents[i] <= parents.length - 1 for every node i that is not the root.
# parents[root] == -1
# 1 <= queries.length <= 3 * 104
# 0 <= nodei <= parents.length - 1
# 0 <= vali <= 2 * 105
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
# ### 1. Brute Force – Python

python

```python

class Solution:
    def maxGeneticDifference(self, parents: List[int], queries: List[List[int]]) -> List[int]:
        ans = []

        for node, val in queries:
            best = 0

            while node != -1:
                best = max(best, val ^ node)
                node = parents[node]

            ans.append(best)

        return ans
```

Time Complexity: O(Q × N) Space Complexity: O(Q)

### 2. Optimal – Python (DFS + Binary Trie)

Optimalpython

```python

class Solution:
    def maxGeneticDifference(self, parents: List[int], queries: List[List[int]]) -> List[int]:
        n = len(parents)
        children = [[] for _ in range(n)]
        root = -1

        for i, p in enumerate(parents):
            if p == -1:
                root = i
            else:
                children[p].append(i)

        qmap = [[] for _ in range(n)]

        for i, (node, val) in enumerate(queries):
            qmap[node].append((val, i))

        zero = [0]
        one = [0]
        count = [0]

        def update(num, delta):
            cur = 0
            count[cur] += delta

            for bit in range(17, -1, -1):
                b = (num >> bit) & 1

                if b == 0:
                    nxt = zero[cur]
                    if nxt == 0:
                        nxt = len(count)
                        zero[cur] = nxt
                        zero.append(0)
                        one.append(0)
                        count.append(0)
                else:
                    nxt = one[cur]
                    if nxt == 0:
                        nxt = len(count)
                        one[cur] = nxt
                        zero.append(0)
                        one.append(0)
                        count.append(0)

                cur = nxt
                count[cur] += delta

        def get_max(num):
            cur = 0
            ans = 0

            for bit in range(17, -1, -1):
                b = (num >> bit) & 1

                if b == 0:
                    preferred = one[cur]
                    if preferred != 0 and count[preferred] > 0:
                        ans |= (1 << bit)
                        cur = preferred
                    else:
                        cur = zero[cur]
                else:
                    preferred = zero[cur]
                    if preferred != 0 and count[preferred] > 0:
                        ans |= (1 << bit)
                        cur = preferred
                    else:
                        cur = one[cur]

            return ans

        ans = [0] * len(queries)

        stack = [(root, False)]

        while stack:
            node, exiting = stack.pop()

            if exiting:
                update(node, -1)
                continue

            update(node, 1)

            for val, idx in qmap[node]:
                ans[idx] = get_max(val)

            stack.append((node, True))

            for child in children[node]:
                stack.append((child, False))

        return ans
```

Time Complexity: O((N + Q) × 18) = O(N + Q)

Space Complexity: O(18 × N + Q)
