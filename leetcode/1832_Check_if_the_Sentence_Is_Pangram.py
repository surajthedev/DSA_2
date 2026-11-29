# A pangram is a sentence where every letter of the English alphabet appears at least once.

# Given a string sentence containing only lowercase English letters, return true if sentence is a pangram, or false otherwise.



# Example 1:

# Input: sentence = "thequickbrownfoxjumpsoverthelazydog"
# Output: true
# Explanation: sentence contains at least one of every letter of the English alphabet.
# Example 2:

# Input: sentence = "leetcode"
# Output: false


# Constraints:

# 1 <= sentence.length <= 1000
# sentence consists of lowercase English letters.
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
#
# ### 1. Brute Force Approach

python

```python

class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        for ch in "abcdefghijklmnopqrstuvwxyz":
            if ch not in sentence:
                return False

        return True
```

### 2. Optimal Approach (Set)

Optimalpython

```python

class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        return len(set(sentence)) == 26
```

Time Complexity:

- Brute Force: $O(26 \times n)$
- Optimal: $O(n)$

Space Complexity:

- Brute Force: $O(1)$
- Optimal: $O(1)$
