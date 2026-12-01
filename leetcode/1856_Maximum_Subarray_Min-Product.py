# The min-product of an array is equal to the minimum value in the array multiplied by the array's sum.

# For example, the array [3,2,5] (minimum value is 2) has a min-product of 2 * (3+2+5) = 2 * 10 = 20.
# Given an array of integers nums, return the maximum min-product of any non-empty subarray of nums. Since the answer may be large, return it modulo 109 + 7.

# Note that the min-product should be maximized before performing the modulo operation. Testcases are generated such that the maximum min-product without modulo will fit in a 64-bit signed integer.

# A subarray is a contiguous part of an array.



# Example 1:

# Input: nums = [1,2,3,2]
# Output: 14
# Explanation: The maximum min-product is achieved with the subarray [2,3,2] (minimum value is 2).
# 2 * (2+3+2) = 2 * 7 = 14.
# Example 2:

# Input: nums = [2,3,3,1,2]
# Output: 18
# Explanation: The maximum min-product is achieved with the subarray [3,3] (minimum value is 3).
# 3 * (3+3) = 3 * 6 = 18.
# Example 3:

# Input: nums = [3,1,5,6,4,2]
# Output: 60
# Explanation: The maximum min-product is achieved with the subarray [5,6,4] (minimum value is 4).
# 4 * (5+6+4) = 4 * 15 = 60.


# Constraints:

# 1 <= nums.length <= 105
# 1 <= nums[i] <= 107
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
# ### 1. Brute Force – Python

python

```python
class Solution:
    def maxSumMinProduct(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0

        for i in range(n):
            total = 0
            mini = float('inf')

            for j in range(i, n):
                total += nums[j]
                mini = min(mini, nums[j])

                ans = max(ans, mini * total)

        return ans % (10**9 + 7)
```

**Time Complexity****:** O(n²) **Space Complexity****:** O(1)

### 2. Optimal – Prefix Sum + Monotonic Stack

python

```python
class Solution:
    def maxSumMinProduct(self, nums: List[int]) -> int:
        n = len(nums)
        mod = 10**9 + 7

        prefix = [0] * (n + 1)

        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        stack = []
        ans = 0

        for i in range(n + 1):
            curr = nums[i] if i < n else 0

            while stack and nums[stack[-1]] > curr:
                idx = stack.pop()

                left = stack[-1] + 1 if stack else 0
                right = i - 1

                total = prefix[right + 1] - prefix[left]
                ans = max(ans, nums[idx] * total)

            stack.append(i)

        return ans % mod
```
