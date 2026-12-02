# You are given two integer arrays nums1 and nums2 of length n.

# The XOR sum of the two integer arrays is (nums1[0] XOR nums2[0]) + (nums1[1] XOR nums2[1]) + ... + (nums1[n - 1] XOR nums2[n - 1]) (0-indexed).

# For example, the XOR sum of [1,2,3] and [3,2,1] is equal to (1 XOR 3) + (2 XOR 2) + (3 XOR 1) = 2 + 0 + 2 = 4.
# Rearrange the elements of nums2 such that the resulting XOR sum is minimized.

# Return the XOR sum after the rearrangement.



# Example 1:

# Input: nums1 = [1,2], nums2 = [2,3]
# Output: 2
# Explanation: Rearrange nums2 so that it becomes [3,2].
# The XOR sum is (1 XOR 3) + (2 XOR 2) = 2 + 0 = 2.
# Example 2:

# Input: nums1 = [1,0,3], nums2 = [5,3,4]
# Output: 8
# Explanation: Rearrange nums2 so that it becomes [5,4,3].
# The XOR sum is (1 XOR 5) + (0 XOR 4) + (3 XOR 3) = 4 + 4 + 0 = 8.


# Constraints:

# n == nums1.length
# n == nums2.length
# 1 <= n <= 14
# 0 <= nums1[i], nums2[i] <= 107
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
# ### 1. Brute Force Approach (Permutation)

python

```python
class Solution:
    def minimumXORSum(self, nums1: List[int], nums2: List[int]) -> int:
        from itertools import permutations

        ans = float('inf')

        for p in permutations(nums2):
            total = 0

            for i in range(len(nums1)):
                total += nums1[i] ^ p[i]

            ans = min(ans, total)

        return ans
```

### 2. Optimal Approach (Bitmask DP)

python

```python
class Solution:
    def minimumXORSum(self, nums1: List[int], nums2: List[int]) -> int:
        n = len(nums1)

        dp = [float('inf')] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            i = bin(mask).count('1')

            if i == n:
                continue

            for j in range(n):
                if not (mask & (1 << j)):
                    new_mask = mask | (1 << j)

                    cost = nums1[i] ^ nums2[j]

                    dp[new_mask] = min(
                        dp[new_mask],
                        dp[mask] + cost
                    )

        return dp[(1 << n) - 1]
```
