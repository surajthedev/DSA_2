# There is a binary tree rooted at 0 consisting of n nodes. The nodes are labeled from 0 to n - 1. You are given a 0-indexed integer array parents representing the tree, where parents[i] is the parent of node i. Since node 0 is the root, parents[0] == -1.

# Each node has a score. To find the score of a node, consider if the node and the edges connected to it were removed. The tree would become one or more non-empty subtrees. The size of a subtree is the number of the nodes in it. The score of the node is the product of the sizes of all those subtrees.

# Return the number of nodes that have the highest score.



# Example 1:

# example-1
# Input: parents = [-1,2,0,2,0]
# Output: 3
# Explanation:
# - The score of node 0 is: 3 * 1 = 3
# - The score of node 1 is: 4 = 4
# - The score of node 2 is: 1 * 1 * 2 = 2
# - The score of node 3 is: 4 = 4
# - The score of node 4 is: 4 = 4
# The highest score is 4, and three nodes (node 1, node 3, and node 4) have the highest score.
# Example 2:

# example-2
# Input: parents = [-1,2,0]
# Output: 2
# Explanation:
# - The score of node 0 is: 2 = 2
# - The score of node 1 is: 2 = 2
# - The score of node 2 is: 1 * 1 = 1
# The highest score is 2, and two nodes (node 0 and node 1) have the highest score.


# Constraints:

# n == parents.length
# 2 <= n <= 105
# parents[0] == -1
# 0 <= parents[i] <= n - 1 for i != 0
# parents represents a valid binary tree.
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
# 1. Brute Force Approach — DFS

python


from typing import List

class Solution:
    def countHighestScoreNodes(self, parents: List[int]) -> int:
        n = len(parents)

        children = [[] for _ in range(n)]

        for i in range(1, n):
            children[parents[i]].append(i)

        scores = []

        def dfs(node):
            size = 1
            for child in children[node]:
                size += dfs(child)
            return size

        for node in range(n):
            score = 1
            remaining = n - 1

            for child in children[node]:
                size = dfs(child)
                score *= size
                remaining -= size

            if remaining > 0:
                score *= remaining

            scores.append(score)

        maximum = max(scores)

        return scores.count(maximum)


2. Optimal Approach — Single DFS + Subtree Size

O(n) Time | O(n) Spacepython


from typing import List

class Solution:
    def countHighestScoreNodes(self, parents: List[int]) -> int:
        n = len(parents)

        children = [[] for _ in range(n)]

        for i in range(1, n):
            children[parents[i]].append(i)

        max_score = 0
        count = 0

        def dfs(node):
            nonlocal max_score, count

            size = 1
            score = 1

            for child in children[node]:
                child_size = dfs(child)
                size += child_size
                score *= child_size

            remaining = n - size

            if remaining > 0:
                score *= remaining

            if score > max_score:
                max_score = score
                count = 1
            elif score == max_score:
                count += 1

            return size

        dfs(0)

        return count
