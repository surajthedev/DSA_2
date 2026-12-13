# You are given an integer array nums of 2 * n integers. You need to partition nums into two arrays of length n to minimize the absolute difference of the sums of the arrays. To partition nums, put each element of nums into one of the two arrays.

# Return the minimum possible absolute difference.



# Example 1:

# example-1
# Input: nums = [3,9,7,3]
# Output: 2
# Explanation: One optimal partition is: [3,9] and [7,3].
# The absolute difference between the sums of the arrays is abs((3 + 9) - (7 + 3)) = 2.
# Example 2:

# Input: nums = [-36,36]
# Output: 72
# Explanation: One optimal partition is: [-36] and [36].
# The absolute difference between the sums of the arrays is abs((-36) - (36)) = 72.
# Example 3:

# example-3
# Input: nums = [2,-1,0,4,-2,-9]
# Output: 0
# Explanation: One optimal partition is: [2,4,-9] and [-1,0,-2].
# The absolute difference between the sums of the arrays is abs((2 + 4 + -9) - (-1 + 0 + -2)) = 0.


# Constraints:

# 1 <= n <= 15
# nums.length == 2 * n
# -107 <= nums[i] <= 107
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
# 1. Brute Force Approach (Combinations)

python

class Solution:
    def minimumDifference(self, nums: List[int]) -> int:
        from itertools import combinations

        n = len(nums) // 2
        total = sum(nums)
        ans = float('inf')

        for comb in combinations(nums, n):
            s = sum(comb)
            ans = min(ans, abs(total - 2 * s))

        return ans

Time Complexity: O(2ⁿ × n) where n is the array length.

2. Optimal Approach (Meet in the Middle + Binary Search)

python

class Solution:
    def minimumDifference(self, nums: List[int]) -> int:
        from itertools import combinations
        from bisect import bisect_left

        n = len(nums) // 2
        total = sum(nums)

        left = [[] for _ in range(n + 1)]
        right = [[] for _ in range(n + 1)]

        for mask in range(1 << n):
            s1 = 0
            s2 = 0
            count = 0

            for i in range(n):
                if mask & (1 << i):
                    s1 += nums[i]
                    s2 += nums[i + n]
                    count += 1

            left[count].append(s1)
            right[count].append(s2)

        for arr in right:
            arr.sort()

        ans = float('inf')

        for count in range(n + 1):
            a = left[count]
            b = right[n - count]

            for s in a:
                target = (total - 2 * s) / 2
                idx = bisect_left(b, target)

                if idx < len(b):
                    ans = min(ans, abs(total - 2 * (s + b[idx])))

                if idx > 0:
                    ans = min(ans, abs(total - 2 * (s + b[idx - 1])))

        return ans

Complexity:

Approach | Time | Space
Brute Force | O(C(2n,n) × n) | O(n)
Optimal | O(n × 2ⁿ + 2ⁿ log 2ⁿ) | O(2ⁿ)
