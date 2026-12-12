# You are given an integer array nums. In one operation, you can replace any element in nums with any integer.

# nums is considered continuous if both of the following conditions are fulfilled:

# All elements in nums are unique.
# The difference between the maximum element and the minimum element in nums equals nums.length - 1.
# For example, nums = [4, 2, 5, 3] is continuous, but nums = [1, 2, 3, 5, 6] is not continuous.

# Return the minimum number of operations to make nums continuous.



# Example 1:

# Input: nums = [4,2,5,3]
# Output: 0
# Explanation: nums is already continuous.
# Example 2:

# Input: nums = [1,2,3,5,6]
# Output: 1
# Explanation: One possible solution is to change the last element to 4.
# The resulting array is [1,2,3,5,4], which is continuous.
# Example 3:

# Input: nums = [1,10,100,1000]
# Output: 3
# Explanation: One possible solution is to:
# - Change the second element to 2.
# - Change the third element to 3.
# - Change the fourth element to 4.
# The resulting array is [1,2,3,4], which is continuous.


# Constraints:

# 1 <= nums.length <= 105
# 1 <= nums[i] <= 109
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
# 1. Brute Force Approach — O(n²)

python

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        ans = n

        for num in nums:
            left = num
            right = num + n - 1

            count = 0
            seen = set()

            for x in nums:
                if left <= x <= right and x not in seen:
                    count += 1
                    seen.add(x)

            ans = min(ans, n - count)

        return ans

2. Optimal Approach — O(n log n)

python

class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        nums = sorted(set(nums))

        ans = n
        j = 0

        for i in range(len(nums)):
            while j < len(nums) and nums[j] < nums[i] + n:
                j += 1

            count = j - i
            ans = min(ans, n - count)

        return ans
