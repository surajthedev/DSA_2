# You are given a 0-indexed string s and are tasked with finding two non-intersecting palindromic substrings of odd length such that the product of their lengths is maximized.

# More formally, you want to choose four integers i, j, k, l such that 0 <= i <= j < k <= l < s.length and both the substrings s[i...j] and s[k...l] are palindromes and have odd lengths. s[i...j] denotes a substring from index i to index j inclusive.

# Return the maximum possible product of the lengths of the two non-intersecting palindromic substrings.

# A palindrome is a string that is the same forward and backward. A substring is a contiguous sequence of characters in a string.



# Example 1:

# Input: s = "ababbb"
# Output: 9
# Explanation: Substrings "aba" and "bbb" are palindromes with odd length. product = 3 * 3 = 9.
# Example 2:

# Input: s = "zaaaxbbby"
# Output: 9
# Explanation: Substrings "aaa" and "bbb" are palindromes with odd length. product = 3 * 3 = 9.


# Constraints:

# 2 <= s.length <= 105
# s consists of lowercase English letters.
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
# ### 1. Brute Force Approach (Expand Around Center)

For understanding only — not suitable for n = 10⁵.

python

```python

class Solution:
    def maxProduct(self, s: str) -> int:
        n = len(s)
        palindromes = []

        for center in range(n):
            left = right = center

            while left >= 0 and right < n and s[left] == s[right]:
                palindromes.append((left, right, right - left + 1))
                left -= 1
                right += 1

        ans = 0

        for i, (l1, r1, len1) in enumerate(palindromes):
            for l2, r2, len2 in palindromes[i + 1:]:
                if r1 < l2 or r2 < l1:
                    ans = max(ans, len1 * len2)

        return ans
```

Time Complexity: O(n³)

Space Complexity: O(n²)

### 2. Optimal Approach (Manacher's Algorithm + Prefix/Suffix Maximum)


class Solution:
    def maxProduct(self, s: str) -> int:
        n = len(s)
        d = [0] * n
        l, r = 0, -1

        # Manacher's algorithm
        for i in range(n):
            k = 1 if i > r else min(d[l + r - i], r - i + 1)

            while i - k >= 0 and i + k < n and s[i-k] == s[i+k]:
                k += 1

            d[i] = k

            if i + k - 1 > r:
                l = i - k + 1
                r = i + k - 1

        left = [0] * n
        right = [0] * n

        # Maximum odd palindrome ending at each index
        for i in range(n):
            left[i + d[i] - 1] = max(
                left[i + d[i] - 1],
                2 * d[i] - 1
            )

        # Propagate maximum lengths
        for i in range(n - 1, 0, -1):
            left[i - 1] = max(left[i - 1], left[i] - 2)

        # Prefix maximum
        for i in range(1, n):
            left[i] = max(left[i], left[i - 1])

        # Maximum odd palindrome starting at each index
        for i in range(n):
            right[i - d[i] + 1] = max(
                right[i - d[i] + 1],
                2 * d[i] - 1
            )

        # Propagate maximum lengths
        for i in range(n - 1):
            right[i + 1] = max(right[i + 1], right[i] - 2)

        # Suffix maximum
        for i in range(n - 2, -1, -1):
            right[i] = max(right[i], right[i + 1])

        ans = 0

        for i in range(n - 1):
            ans = max(ans, left[i] * right[i + 1])

        return ans
