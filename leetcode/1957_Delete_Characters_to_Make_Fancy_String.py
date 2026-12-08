# A fancy string is a string where no three consecutive characters are equal.

# Given a string s, delete the minimum possible number of characters from s to make it fancy.

# Return the final string after the deletion. It can be shown that the answer will always be unique.



# Example 1:

# Input: s = "leeetcode"
# Output: "leetcode"
# Explanation:
# Remove an 'e' from the first group of 'e's to create "leetcode".
# No three consecutive characters are equal, so return "leetcode".
# Example 2:

# Input: s = "aaabaaaa"
# Output: "aabaa"
# Explanation:
# Remove an 'a' from the first group of 'a's to create "aabaaaa".
# Remove two 'a's from the second group of 'a's to create "aabaa".
# No three consecutive characters are equal, so return "aabaa".
# Example 3:

# Input: s = "aab"
# Output: "aab"
# Explanation: No three consecutive characters are equal, so return "aab".


# Constraints:

# 1 <= s.length <= 105
# s consists only of lowercase English letters.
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
    def makeFancyString(self, s: str) -> str:
        ans = []

        for ch in s:
            ans.append(ch)

            while len(ans) >= 3 and ans[-1] == ans[-2] == ans[-3]:
                ans.pop()

        return ''.join(ans)
```

Time Complexity: O(n)

Space Complexity: O(n)

### 2. Optimal Approach (Greedy)

Optimalpython

```python

class Solution:
    def makeFancyString(self, s: str) -> str:
        ans = []

        for ch in s:
            if len(ans) >= 2 and ans[-1] == ans[-2] == ch:
                continue

            ans.append(ch)

        return ''.join(ans)
```

Time Complexity: O(n)

Space Complexity: O(n)
