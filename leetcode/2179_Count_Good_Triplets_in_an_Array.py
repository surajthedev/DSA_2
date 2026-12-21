# You are given two 0-indexed arrays nums1 and nums2 of length n, both of which are permutations of [0, 1, ..., n - 1].

# A good triplet is a set of 3 distinct values which are present in increasing order by position both in nums1 and nums2. In other words, if we consider pos1v as the index of the value v in nums1 and pos2v as the index of the value v in nums2, then a good triplet will be a set (x, y, z) where 0 <= x, y, z <= n - 1, such that pos1x < pos1y < pos1z and pos2x < pos2y < pos2z.

# Return the total number of good triplets.



# Example 1:

# Input: nums1 = [2,0,1,3], nums2 = [0,1,2,3]
# Output: 1
# Explanation:
# There are 4 triplets (x,y,z) such that pos1x < pos1y < pos1z. They are (2,0,1), (2,0,3), (2,1,3), and (0,1,3).
# Out of those triplets, only the triplet (0,1,3) satisfies pos2x < pos2y < pos2z. Hence, there is only 1 good triplet.
# Example 2:

# Input: nums1 = [4,0,1,3,2], nums2 = [4,1,0,2,3]
# Output: 4
# Explanation: The 4 good triplets are (4,0,3), (4,0,2), (4,1,3), and (4,1,2).


# Constraints:

# n == nums1.length == nums2.length
# 3 <= n <= 105
# 0 <= nums1[i], nums2[i] <= n - 1
# nums1 and nums2 are permutations of [0, 1, ..., n - 1].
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
# Brute Force Approach — O(n³)

python


class Solution:
    def goodTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)
        pos = {num: i for i, num in enumerate(nums2)}

        arr = [pos[num] for num in nums1]
        ans = 0

        for i in range(n):
            for j in range(i + 1, n):
                for k in range(j + 1, n):
                    if arr[i] < arr[j] < arr[k]:
                        ans += 1

        return ans


Optimal Approach — Fenwick Tree (BIT)

RecommendedTime: O(n log n) · Space: O(n)

python


class Solution:
    def goodTriplets(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)

        pos = [0] * n

        for i, num in enumerate(nums2):
            pos[num] = i

        arr = [pos[num] for num in nums1]

        class FenwickTree:
            def __init__(self, n):
                self.n = n
                self.tree = [0] * (n + 1)

            def update(self, i, val):
                i += 1
                while i <= self.n:
                    self.tree[i] += val
                    i += i & -i

            def query(self, i):
                s = 0
                i += 1

                while i > 0:
                    s += self.tree[i]
                    i -= i & -i

                return s

        bit = FenwickTree(n)
        ans = 0

        for j in range(n):
            left = bit.query(arr[j] - 1)

            right = (n - 1 - arr[j]) - (
                j - left
            )

            ans += left * right

            bit.update(arr[j], 1)

        return ans
