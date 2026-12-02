# Given a binary string s, return true if the longest contiguous segment of 1's is strictly longer than the longest contiguous segment of 0's in s, or return false otherwise.

# For example, in s = "110100010" the longest continuous segment of 1s has length 2, and the longest continuous segment of 0s has length 3.
# Note that if there are no 0's, then the longest continuous segment of 0's is considered to have a length 0. The same applies if there is no 1's.



# Example 1:

# Input: s = "1101"
# Output: true
# Explanation:
# The longest contiguous segment of 1s has length 2: "1101"
# The longest contiguous segment of 0s has length 1: "1101"
# The segment of 1s is longer, so return true.
# Example 2:

# Input: s = "111000"
# Output: false
# Explanation:
# The longest contiguous segment of 1s has length 3: "111000"
# The longest contiguous segment of 0s has length 3: "111000"
# The segment of 1s is not longer, so return false.
# Example 3:

# Input: s = "110100010"
# Output: false
# Explanation:
# The longest contiguous segment of 1s has length 2: "110100010"
# The longest contiguous segment of 0s has length 3: "110100010"
# The segment of 1s is not longer, so return false.


# Constraints:

# 1 <= s.length <= 100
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
# ### 1. Brute Force Approach

python

```python
class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        max1 = 0
        max0 = 0

        for i in range(len(s)):
            count = 0

            for j in range(i, len(s)):
                if s[i] == s[j]:
                    count += 1
                else:
                    break

            if s[i] == '1':
                max1 = max(max1, count)
            else:
                max0 = max(max0, count)

        return max1 > max0
```

### 2. Optimal Approach (Single Pass)

python

```python
class Solution:
    def checkZeroOnes(self, s: str) -> bool:
        max1 = max0 = 0
        count = 0
        prev = ''

        for ch in s:
            if ch == prev:
                count += 1
            else:
                count = 1
                prev = ch

            if ch == '1':
                max1 = max(max1, count)
            else:
                max0 = max(max0, count)

        return max1 > max0
```
