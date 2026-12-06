# A wonderful string is a string where at most one letter appears an odd number of times.

# For example, "ccjjc" and "abab" are wonderful, but "ab" is not.
# Given a string word that consists of the first ten lowercase English letters ('a' through 'j'), return the number of wonderful non-empty substrings in word. If the same substring appears multiple times in word, then count each occurrence separately.

# A substring is a contiguous sequence of characters in a string.



# Example 1:

# Input: word = "aba"
# Output: 4
# Explanation: The four wonderful substrings are underlined below:
# - "aba" -> "a"
# - "aba" -> "b"
# - "aba" -> "a"
# - "aba" -> "aba"
# Example 2:

# Input: word = "aabb"
# Output: 9
# Explanation: The nine wonderful substrings are underlined below:
# - "aabb" -> "a"
# - "aabb" -> "aa"
# - "aabb" -> "aab"
# - "aabb" -> "aabb"
# - "aabb" -> "a"
# - "aabb" -> "abb"
# - "aabb" -> "b"
# - "aabb" -> "bb"
# - "aabb" -> "b"
# Example 3:

# Input: word = "he"
# Output: 2
# Explanation: The two wonderful substrings are underlined below:
# - "he" -> "h"
# - "he" -> "e"


# Constraints:

# 1 <= word.length <= 105
# word consists of lowercase English letters from 'a' to 'j'.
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
    def wonderfulSubstrings(self, word: str) -> int:
        n = len(word)
        ans = 0

        for i in range(n):
            freq = [0] * 10

            for j in range(i, n):
                freq[ord(word[j]) - ord('a')] += 1

                odd = sum(count % 2 for count in freq)

                if odd <= 1:
                    ans += 1

        return ans
```

Time: `O(N²)` Space: `O(1)`

### 2. Optimal Approach (Bitmask + Prefix XOR)

python

```python
class Solution:
    def wonderfulSubstrings(self, word: str) -> int:
        count = [0] * (1 << 10)
        count[0] = 1

        mask = 0
        ans = 0

        for ch in word:
            bit = ord(ch) - ord('a')
            mask ^= (1 << bit)

            ans += count[mask]

            for i in range(10):
                ans += count[mask ^ (1 << i)]

            count[mask] += 1

        return ans
```

Time: `O(10 * N)` Space: `O(2¹⁰)`
