# Given an integer n, return true if n has exactly three positive divisors. Otherwise, return false.

# An integer m is a divisor of n if there exists an integer k such that n = k * m.



# Example 1:

# Input: n = 2
# Output: false
# Explantion: 2 has only two divisors: 1 and 2.
# Example 2:

# Input: n = 4
# Output: true
# Explantion: 4 has three divisors: 1, 2, and 4.


# Constraints:

# 1 <= n <= 104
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

class Solution:
    def isThree(self, n: int) -> bool:
        count = 0

        for i in range(1, n + 1):
            if n % i == 0:
                count += 1

            if count > 3:
                return False

        return count == 3
```

Time Complexity: O(n)

Space Complexity: O(1)

### 2. Optimal Approach (Perfect Square + Prime)

Optimalpython

```python

class Solution:
    def isThree(self, n: int) -> bool:
        root = int(n ** 0.5)

        if root * root != n:
            return False

        if root < 2:
            return False

        for i in range(2, int(root ** 0.5) + 1):
            if root % i == 0:
                return False

        return True
```

Time Complexity: O(√n)

Space Complexity: O(1)
