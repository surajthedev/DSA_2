# You are given an array nums that consists of positive integers.

# The GCD of a sequence of numbers is defined as the greatest integer that divides all the numbers in the sequence evenly.

# For example, the GCD of the sequence [4,6,16] is 2.
# A subsequence of an array is a sequence that can be formed by removing some elements (possibly none) of the array.

# For example, [2,5,10] is a subsequence of [1,2,1,2,4,1,5,10].
# Return the number of different GCDs among all non-empty subsequences of nums.



# Example 1:


# Input: nums = [6,10,3]
# Output: 5
# Explanation: The figure shows all the non-empty subsequences and their GCDs.
# The different GCDs are 6, 10, 3, 2, and 1.
# Example 2:

# Input: nums = [5,15,40,5,6]
# Output: 7


# Constraints:

# 1 <= nums.length <= 105
# 1 <= nums[i] <= 2 * 105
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
#
# ### 1. Brute Force Approach

python

```python

from math import gcd
from functools import reduce

class Solution:
    def countDifferentSubsequenceGCDs(self, nums):
        n = len(nums)
        gcds = set()

        for mask in range(1, 1 << n):
            current_gcd = 0

            for i in range(n):
                if mask & (1 << i):
                    current_gcd = gcd(current_gcd, nums[i])

            gcds.add(current_gcd)

        return len(gcds)
```

Time Complexity: $O(2^n \cdot n \cdot \log M)$

Space Complexity: $O(2^n)$

### 2. Optimal Approach (GCD + Multiples)

Optimalpython

```python

from math import gcd

class Solution:
    def countDifferentSubsequenceGCDs(self, nums):
        max_num = max(nums)

        present = [False] * (max_num + 1)

        for num in nums:
            present[num] = True

        ans = 0

        for target in range(1, max_num + 1):
            current_gcd = 0

            for multiple in range(target, max_num + 1, target):
                if present[multiple]:
                    current_gcd = gcd(current_gcd, multiple)

                if current_gcd == target:
                    ans += 1
                    break

        return ans
```

Time Complexity: $O(M \log M)$, where $M = \max(nums)$.

Space Complexity: $O(M)$
