# You are given an array of strings words (0-indexed).

# In one operation, pick two distinct indices i and j, where words[i] is a non-empty string, and move any character from words[i] to any position in words[j].

# Return true if you can make every string in words equal using any number of operations, and false otherwise.



# Example 1:

# Input: words = ["abc","aabc","bc"]
# Output: true
# Explanation: Move the first 'a' in words[1] to the front of words[2],
# to make words[1] = "abc" and words[2] = "abc".
# All the strings are now equal to "abc", so return true.
# Example 2:

# Input: words = ["ab","a"]
# Output: false
# Explanation: It is impossible to make all the strings equal using the operation.


# Constraints:

# 1 <= words.length <= 100
# 1 <= words[i].length <= 100
# words[i] consists of lowercase English letters.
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
    def makeEqual(self, words):
        total = {}

        for word in words:
            for ch in word:
                total[ch] = total.get(ch, 0) + 1

        n = len(words)

        for count in total.values():
            if count % n != 0:
                return False

        return True
```

### 2. Optimal Approach (Character Frequency)

python

```python

class Solution:
    def makeEqual(self, words):
        freq = [0] * 26

        for word in words:
            for ch in word:
                freq[ord(ch) - ord('a')] += 1

        n = len(words)

        return all(count % n == 0 for count in freq)
```
