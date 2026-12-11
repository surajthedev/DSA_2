# You are given an integer array nums, and you can perform the following operation any number of times on nums:

# Swap the positions of two elements nums[i] and nums[j] if gcd(nums[i], nums[j]) > 1 where gcd(nums[i], nums[j]) is the greatest common divisor of nums[i] and nums[j].
# Return true if it is possible to sort nums in non-decreasing order using the above swap method, or false otherwise.



# Example 1:

# Input: nums = [7,21,3]
# Output: true
# Explanation: We can sort [7,21,3] by performing the following operations:
# - Swap 7 and 21 because gcd(7,21) = 7. nums = [21,7,3]
# - Swap 21 and 3 because gcd(21,3) = 3. nums = [3,7,21]
# Example 2:

# Input: nums = [5,2,6,2]
# Output: false
# Explanation: It is impossible to sort the array because 5 cannot be swapped with any other element.
# Example 3:

# Input: nums = [10,5,9,3,15]
# Output: true
# We can sort [10,5,9,3,15] by performing the following operations:
# - Swap 10 and 15 because gcd(10,15) = 5. nums = [15,5,9,3,10]
# - Swap 15 and 3 because gcd(15,3) = 3. nums = [3,5,9,15,10]
# - Swap 10 and 15 because gcd(10,15) = 5. nums = [3,5,9,10,15]


# Constraints:

# 1 <= nums.length <= 3 * 104
# 2 <= nums[i] <= 105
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
# Brute Force Approach — Graph + DFS

python

class Solution:
    def gcdSort(self, nums: List[int]) -> bool:
        from math import gcd

        n = len(nums)
        graph = [[] for _ in range(n)]

        for i in range(n):
            for j in range(i + 1, n):
                if gcd(nums[i], nums[j]) > 1:
                    graph[i].append(j)
                    graph[j].append(i)

        visited = [False] * n
        target = sorted(nums)

        for i in range(n):
            if visited[i]:
                continue

            stack = [i]
            visited[i] = True
            indices = []
            values = []

            while stack:
                node = stack.pop()
                indices.append(node)
                values.append(nums[node])

                for nei in graph[node]:
                    if not visited[nei]:
                        visited[nei] = True
                        stack.append(nei)

            indices.sort()
            values.sort()

            for idx, val in zip(indices, values):
                nums[idx] = val

        return nums == target

Time Complexity: O(n^2 \log M)

Space Complexity: O(n^2)

Optimal Approach — DSU (Union Find)

python

class Solution:
    def gcdSort(self, nums: List[int]) -> bool:
        n = len(nums)
        mx = max(nums)

        parent = list(range(mx + 1))
        rank = [0] * (mx + 1)

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return

            if rank[px] < rank[py]:
                px, py = py, px

            parent[py] = px

            if rank[px] == rank[py]:
                rank[px] += 1

        spf = list(range(mx + 1))

        for i in range(2, int(mx ** 0.5) + 1):
            if spf[i] == i:
                for j in range(i * i, mx + 1, i):
                    if spf[j] == j:
                        spf[j] = i

        for num in nums:
            x = num

            while x > 1:
                p = spf[x]
                union(num, p)

                while x % p == 0:
                    x //= p

        sorted_nums = sorted(nums)

        for a, b in zip(nums, sorted_nums):
            if find(a) != find(b):
                return False

        return True

Time Complexity: O(M \log\log M + n\log M + n\log n)

Space Complexity: O(M)

Where M = \max(nums).
