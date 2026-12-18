# You are given an array of strings words. Each element of words consists of two lowercase English letters.

# Create the longest possible palindrome by selecting some elements from words and concatenating them in any order. Each element can be selected at most once.

# Return the length of the longest palindrome that you can create. If it is impossible to create any palindrome, return 0.

# A palindrome is a string that reads the same forward and backward.



# Example 1:

# Input: words = ["lc","cl","gg"]
# Output: 6
# Explanation: One longest palindrome is "lc" + "gg" + "cl" = "lcggcl", of length 6.
# Note that "clgglc" is another longest palindrome that can be created.
# Example 2:

# Input: words = ["ab","ty","yt","lc","cl","ab"]
# Output: 8
# Explanation: One longest palindrome is "ty" + "lc" + "cl" + "yt" = "tylcclyt", of length 8.
# Note that "lcyttycl" is another longest palindrome that can be created.
# Example 3:

# Input: words = ["cc","ll","xx"]
# Output: 2
# Explanation: One longest palindrome is "cc", of length 2.
# Note that "ll" is another longest palindrome that can be created, and so is "xx".


# Constraints:

# 1 <= words.length <= 105
# words[i].length == 2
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
#
#
#
#
#
#
#
#
# Brute Force — O(n) Time, O(n) Space

python

from collections import Counter

class Solution:
    def longestPalindrome(self, words: List[str]) -> int:
        count = Counter(words)
        ans = 0
        center = False

        for word in list(count):
            if word[0] == word[1]:
                pairs = count[word] // 2
                ans += pairs * 4

                if count[word] % 2:
                    center = True

                count[word] = 0

            else:
                rev = word[::-1]

                if word < rev:
                    pairs = min(count[word], count[rev])
                    ans += pairs * 4

        if center:
            ans += 2

        return ans

Optimal — O(n) Time, O(1) Space

python

class Solution:
    def longestPalindrome(self, words: List[str]) -> int:
        count = [0] * 676

        for word in words:
            idx = (ord(word[0]) - 97) * 26 + ord(word[1]) - 97
            count[idx] += 1

        ans = 0
        center = False

        for i in range(676):
            a = i // 26
            b = i % 26
            rev = b * 26 + a

            if a == b:
                ans += (count[i] // 2) * 4

                if count[i] % 2:
                    center = True

            elif i < rev:
                ans += min(count[i], count[rev]) * 4

        if center:
            ans += 2

        return ans
