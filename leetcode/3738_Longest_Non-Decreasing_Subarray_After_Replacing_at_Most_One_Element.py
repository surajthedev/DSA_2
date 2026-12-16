# You are given an integer array nums.

# You are allowed to replace at most one element in the array with any other integer value of your choice.

# Return the length of the longest non-decreasing subarray that can be obtained after performing at most one replacement.

# An array is said to be non-decreasing if each element is greater than or equal to its previous one (if it exists).



# Example 1:

# Input: nums = [1,2,3,1,2]

# Output: 4

# Explanation:

# Replacing nums[3] = 1 with 3 gives the array [1, 2, 3, 3, 2].

# The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.

# Example 2:

# Input: nums = [2,2,2,2,2]

# Output: 5

# Explanation:

# All elements in nums are equal, so it is already non-decreasing and the entire nums forms a subarray of length 5.



# Constraints:

# 1 <= nums.length <= 105
# -109 <= nums[i] <= 109​​​​​​​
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
# Brute Force

python

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 1

        for i in range(n):
            for j in range(i, n):
                arr = nums[i:j + 1]

                if all(arr[k] <= arr[k + 1] for k in range(len(arr) - 1)):
                    ans = max(ans, len(arr))
                    continue

                for k in range(len(arr)):
                    temp = arr[:]
                    temp[k] = float('-inf')

                    if all(temp[x] <= temp[x + 1] for x in range(len(temp) - 1)):
                        ans = max(ans, len(arr))
                        break

                    temp[k] = float('inf')

                    if all(temp[x] <= temp[x + 1] for x in range(len(temp) - 1)):
                        ans = max(ans, len(arr))
                        break

        return ans

Time Complexity: O(n⁴)

Optimal Approach — O(n)

python

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left)

        for i in range(n):
            l = left[i - 1] if i > 0 else 0
            r = right[i + 1] if i < n - 1 else 0

            ans = max(ans, l + 1, r + 1)

            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, l + 1 + r)

        return min(ans, n)

Time Complexity: O(n) Space Complexity: O(n)
