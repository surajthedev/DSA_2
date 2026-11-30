# You are given a 0-indexed string s that has lowercase English letters in its even indices and digits in its odd indices.

# You must perform an operation shift(c, x), where c is a character and x is a digit, that returns the xth character after c.

# For example, shift('a', 5) = 'f' and shift('x', 0) = 'x'.
# For every odd index i, you want to replace the digit s[i] with the result of the shift(s[i-1], s[i]) operation.

# Return s after replacing all digits. It is guaranteed that shift(s[i-1], s[i]) will never exceed 'z'.

# Note that shift(c, x) is not a preloaded function, but an operation to be implemented as part of the solution.



# Example 1:

# Input: s = "a1c1e1"
# Output: "abcdef"
# Explanation: The digits are replaced as follows:
# - s[1] -> shift('a',1) = 'b'
# - s[3] -> shift('c',1) = 'd'
# - s[5] -> shift('e',1) = 'f'
# Example 2:

# Input: s = "a1b2c3d4e"
# Output: "abbdcfdhe"
# Explanation: The digits are replaced as follows:
# - s[1] -> shift('a',1) = 'b'
# - s[3] -> shift('b',2) = 'd'
# - s[5] -> shift('c',3) = 'f'
# - s[7] -> shift('d',4) = 'h'


# Constraints:

# 1 <= s.length <= 100
# s consists only of lowercase English letters and digits.
# shift(s[i-1], s[i]) <= 'z' for all odd indices i.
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
# ## 1. Brute Force Approach

python

```python

class Solution:
    def replaceDigits(self, s: str) -> str:
        arr = list(s)

        for i in range(1, len(arr), 2):
            shift = int(arr[i])
            new_char = chr(ord(arr[i - 1]) + shift)
            arr[i] = new_char

        return "".join(arr)
```

## 2. Optimal Approach

Optimalpython

```python

class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = []

        for i in range(len(s)):
            if i % 2 == 0:
                ans.append(s[i])
            else:
                ans.append(chr(ord(s[i - 1]) + int(s[i])))

        return "".join(ans)
```

## Complexity

| Approach | Time Complexity | Space Complexity |
| --- | --- | --- |
| Brute Force | O(n) | O(n) |
| Optimal | O(n) | O(n) |
