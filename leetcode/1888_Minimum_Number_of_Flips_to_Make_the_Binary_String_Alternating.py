# You are given a binary string s. You are allowed to perform two types of operations on the string in any sequence:

# Type-1: Remove the character at the start of the string s and append it to the end of the string.
# Type-2: Pick any character in s and flip its value, i.e., if its value is '0' it becomes '1' and vice-versa.
# Return the minimum number of type-2 operations you need to perform such that s becomes alternating.

# The string is called alternating if no two adjacent characters are equal.

# For example, the strings "010" and "1010" are alternating, while the string "0100" is not.


# Example 1:

# Input: s = "111000"
# Output: 2
# Explanation: Use the first operation two times to make s = "100011".
# Then, use the second operation on the third and sixth elements to make s = "101010".
# Example 2:

# Input: s = "010"
# Output: 0
# Explanation: The string is already alternating.
# Example 3:

# Input: s = "1110"
# Output: 1
# Explanation: Use the second operation on the second element to make s = "1010".


# Constraints:

# 1 <= s.length <= 105
# s[i] is either '0' or '1'.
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

class Solution:
    def minFlips(self, s):
        n = len(s)
        ans = n

        for shift in range(n):
            rotated = s[shift:] + s[:shift]

            count1 = 0
            count2 = 0

            for i in range(n):
                if rotated[i] != str(i % 2):
                    count1 += 1

                if rotated[i] != str(1 - (i % 2)):
                    count2 += 1

            ans = min(ans, count1, count2)

        return ans
```

### 2. Optimal Approach (Sliding Window)

python

```python

class Solution:
    def minFlips(self, s):
        n = len(s)
        s = s + s

        ans = n
        count = 0
        left = 0

        for right in range(2 * n):
            if s[right] != str(right % 2):
                count += 1

            if right - left + 1 > n:
                if s[left] != str(left % 2):
                    count -= 1
                left += 1

            if right - left + 1 == n:
                ans = min(ans, count, n - count)

        return ans
```
