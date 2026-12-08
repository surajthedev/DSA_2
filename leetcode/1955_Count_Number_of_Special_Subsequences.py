# A sequence is special if it consists of a positive number of 0s, followed by a positive number of 1s, then a positive number of 2s.

# For example, [0,1,2] and [0,0,1,1,1,2] are special.
# In contrast, [2,1,0], [1], and [0,1,2,0] are not special.
# Given an array nums (consisting of only integers 0, 1, and 2), return the number of different subsequences that are special. Since the answer may be very large, return it modulo 109 + 7.

# A subsequence of an array is a sequence that can be derived from the array by deleting some or no elements without changing the order of the remaining elements. Two subsequences are different if the set of indices chosen are different.



# Example 1:

# Input: nums = [0,1,2,2]
# Output: 3
# Explanation: The special subsequences are bolded [0,1,2,2], [0,1,2,2], and [0,1,2,2].
# Example 2:

# Input: nums = [2,2,0,0]
# Output: 0
# Explanation: There are no special subsequences in [2,2,0,0].
# Example 3:

# Input: nums = [0,1,2,0,1,2]
# Output: 7
# Explanation: The special subsequences are bolded:
# - [0,1,2,0,1,2]
# - [0,1,2,0,1,2]
# - [0,1,2,0,1,2]
# - [0,1,2,0,1,2]
# - [0,1,2,0,1,2]
# - [0,1,2,0,1,2]
# - [0,1,2,0,1,2]


# Constraints:

# 1 <= nums.length <= 105
# 0 <= nums[i] <= 2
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
# ### 1. Brute Force Approach (Recursion)

For understanding only — exponential time, not suitable for the given constraints.

python

```python

class Solution:
    def countSpecialSubsequences(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        ans = 0

        def backtrack(i, state):
            nonlocal ans

            if i == n:
                if state == 3:
                    ans += 1
                return

            backtrack(i + 1, state)

            if state == 0 and nums[i] == 0:
                backtrack(i + 1, 1)

            elif state == 1:
                if nums[i] == 0:
                    backtrack(i + 1, 1)
                elif nums[i] == 1:
                    backtrack(i + 1, 2)

            elif state == 2:
                if nums[i] == 1:
                    backtrack(i + 1, 2)
                elif nums[i] == 2:
                    backtrack(i + 1, 3)

            elif state == 3 and nums[i] == 2:
                backtrack(i + 1, 3)

        backtrack(0, 0)

        return ans % MOD
```

Time Complexity: O(2ⁿ)

Space Complexity: O(n)

### 2. Optimal Approach (Dynamic Programming)

Optimalpython

```python

class Solution:
    def countSpecialSubsequences(self, nums: List[int]) -> int:
        MOD = 10**9 + 7

        dp0 = 0
        dp1 = 0
        dp2 = 0

        for num in nums:
            if num == 0:
                dp0 = (2 * dp0 + 1) % MOD

            elif num == 1:
                dp1 = (2 * dp1 + dp0) % MOD

            else:
                dp2 = (2 * dp2 + dp1) % MOD

        return dp2
```

Time Complexity: O(n)

Space Complexity: O(1)
