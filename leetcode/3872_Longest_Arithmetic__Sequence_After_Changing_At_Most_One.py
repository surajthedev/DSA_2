# You are given an integer array nums.

# A subarray is arithmetic if the difference between consecutive elements in the subarray is constant.

# You can replace at most one element in nums with any integer. Then, you select an arithmetic subarray from nums.

# Return an integer denoting the maximum length of the arithmetic subarray you can select.



# Example 1:

# Input: nums = [9,7,5,10,1]

# Output: 5

# Explanation:

# Replace nums[3] = 10 with 3. The array becomes [9, 7, 5, 3, 1].
# Select the subarray [9, 7, 5, 3, 1], which is arithmetic because consecutive elements have a common difference of -2.
# Example 2:

# Input: nums = [1,2,6,7]

# Output: 3

# Explanation:

# Replace nums[0] = 1 with -2. The array becomes [-2, 2, 6, 7].
# Select the subarray [-2, 2, 6, 7], which is arithmetic because consecutive elements have a common difference of 4.


# Constraints:

# 4 <= nums.length <= 105
# 1 <= nums[i] <= 105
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
# 1. Brute Force — O(n²)

python

class Solution:
    def longestArithmeticSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 2

        for i in range(n):
            for j in range(i + 1, n):
                length = j - i + 1

                if length <= 2:
                    ans = max(ans, length)
                    continue

                d = nums[i + 1] - nums[i]
                changes = 0
                prev = nums[i]

                for k in range(i + 1, j + 1):
                    expected = prev + d

                    if nums[k] != expected:
                        changes += 1

                    prev = expected

                if changes <= 1:
                    ans = max(ans, length)

        return ans

2. Optimal — O(n)

python

class Solution:
    def longestArithmeticSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        if n <= 3:
            return n

        ans = 3

        left = [0] * n
        right = [0] * n

        left[0] = 1
        right[n - 1] = 1

        for i in range(1, n):
            left[i] = (
                left[i - 1] + 1
                if i >= 2 and nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]
                else 2
            )

        for i in range(n - 2, -1, -1):
            right[i] = (
                right[i + 1] + 1
                if i + 2 < n and nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]
                else 2
            )

        for i in range(n):
            ans = max(ans, left[i], right[i])

        for i in range(1, n - 1):
            d = nums[i + 1] - nums[i - 1]

            if d % 2 == 0:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

            if i >= 2:
                d = nums[i + 1] - nums[i - 2]

                if d % 3 == 0:
                    ans = max(ans, left[i - 2] + 1 + right[i + 1])

        return min(ans, n)
