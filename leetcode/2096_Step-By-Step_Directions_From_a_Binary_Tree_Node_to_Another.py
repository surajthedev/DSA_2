# You are given the root of a binary tree with n nodes. Each node is uniquely assigned a value from 1 to n. You are also given an integer startValue representing the value of the start node s, and a different integer destValue representing the value of the destination node t.

# Find the shortest path starting from node s and ending at node t. Generate step-by-step directions of such path as a string consisting of only the uppercase letters 'L', 'R', and 'U'. Each letter indicates a specific direction:

# 'L' means to go from a node to its left child node.
# 'R' means to go from a node to its right child node.
# 'U' means to go from a node to its parent node.
# Return the step-by-step directions of the shortest path from node s to node t.



# Example 1:


# Input: root = [5,1,2,3,null,6,4], startValue = 3, destValue = 6
# Output: "UURL"
# Explanation: The shortest path is: 3 → 1 → 5 → 2 → 6.
# Example 2:


# Input: root = [2,1], startValue = 2, destValue = 1
# Output: "L"
# Explanation: The shortest path is: 2 → 1.


# Constraints:

# The number of nodes in the tree is n.
# 2 <= n <= 105
# 1 <= Node.val <= n
# All the values in the tree are unique.
# 1 <= startValue, destValue <= n
# startValue != destValue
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
# Brute Force — Python (BFS)

python

from collections import deque

class Solution:
    def getDirections(self, root: Optional[TreeNode], startValue: int, destValue: int) -> str:
        graph = {}

        def build(node, parent=None):
            if not node:
                return

            graph[node.val] = []

            if parent:
                graph[node.val].append((parent.val, 'U'))
                graph[parent.val].append((node.val, 'L' if parent.left == node else 'R'))

            build(node.left, node)
            build(node.right, node)

        build(root)

        q = deque([(startValue, "")])
        visited = {startValue}

        while q:
            node, path = q.popleft()

            if node == destValue:
                return path

            for neighbor, direction in graph[node]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    q.append((neighbor, path + direction))

        return ""

Time Complexity: O(n²) Space Complexity: O(n²)

Optimal Approach — Python (LCA + DFS)

python

class Solution:
    def getDirections(self, root: Optional[TreeNode], startValue: int, destValue: int) -> str:

        startPath = []
        destPath = []

        def findPath(node, target, path):
            if not node:
                return False

            if node.val == target:
                return True

            path.append('L')
            if findPath(node.left, target, path):
                return True
            path.pop()

            path.append('R')
            if findPath(node.right, target, path):
                return True
            path.pop()

            return False

        findPath(root, startValue, startPath)
        findPath(root, destValue, destPath)

        i = 0

        while i < len(startPath) and i < len(destPath) and startPath[i] == destPath[i]:
            i += 1

        return 'U' * (len(startPath) - i) + ''.join(destPath[i:])

Time Complexity: O(n) Space Complexity: O(h), where h is tree height.
