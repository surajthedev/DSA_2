# A substring is a contiguous (non-empty) sequence of characters within a string.

# A vowel substring is a substring that only consists of vowels ('a', 'e', 'i', 'o', and 'u') and has all five vowels present in it.

# Given a string word, return the number of vowel substrings in word.



# Example 1:

# Input: word = "aeiouu"
# Output: 2
# Explanation: The vowel substrings of word are as follows (underlined):
# - "aeiouu"
# - "aeiouu"
# Example 2:

# Input: word = "unicornarihan"
# Output: 0
# Explanation: Not all 5 vowels are present, so there are no vowel substrings.
# Example 3:

# Input: word = "cuaieuouac"
# Output: 7
# Explanation: The vowel substrings of word are as follows (underlined):
# - "cuaieuouac"
# - "cuaieuouac"
# - "cuaieuouac"
# - "cuaieuouac"
# - "cuaieuouac"
# - "cuaieuouac"
# - "cuaieuouac"


# Constraints:

# 1 <= word.length <= 100
# word consists of lowercase English letters only.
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
# 1. Brute Force

python

class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        vowels = set("aeiou")
        ans = 0

        for i in range(len(word)):
            for j in range(i, len(word)):
                sub = word[i:j + 1]

                if all(ch in vowels for ch in sub):
                    if len(set(sub)) == 5:
                        ans += 1
                else:
                    break

        return ans

Time Complexity: O(n²) Space Complexity: O(n)

2. Optimal Solution (Sliding Window)

python

class Solution:
    def countVowelSubstrings(self, word: str) -> int:
        def count(k):
            last = {}
            ans = 0
            start = 0

            for i, ch in enumerate(word):
                if ch not in "aeiou":
                    last.clear()
                    start = i + 1
                else:
                    last[ch] = i

                    if len(last) == k:
                        ans += min(last.values()) - start + 1

            return ans

        return count(5)

Time Complexity: O(n) Space Complexity: O(1)
