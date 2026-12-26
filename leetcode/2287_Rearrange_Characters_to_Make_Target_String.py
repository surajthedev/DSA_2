# You are given two 0-indexed strings s and target. You can take some letters from s and rearrange them to form new strings.

# Return the maximum number of copies of target that can be formed by taking letters from s and rearranging them.



# Example 1:

# Input: s = "ilovecodingonleetcode", target = "code"
# Output: 2
# Explanation:
# For the first copy of "code", take the letters at indices 4, 5, 6, and 7.
# For the second copy of "code", take the letters at indices 17, 18, 19, and 20.
# The strings that are formed are "ecod" and "code" which can both be rearranged into "code".
# We can make at most two copies of "code", so we return 2.
# Example 2:

# Input: s = "abcba", target = "abc"
# Output: 1
# Explanation:
# We can make one copy of "abc" by taking the letters at indices 0, 1, and 2.
# We can make at most one copy of "abc", so we return 1.
# Note that while there is an extra 'a' and 'b' at indices 3 and 4, we cannot reuse the letter 'c' at index 2, so we cannot make a second copy of "abc".
# Example 3:

# Input: s = "abbaccaddaeea", target = "aaaaa"
# Output: 1
# Explanation:
# We can make one copy of "aaaaa" by taking the letters at indices 0, 3, 6, 9, and 12.
# We can make at most one copy of "aaaaa", so we return 1.


# Constraints:

# 1 <= s.length <= 100
# 1 <= target.length <= 10
# s and target consist of lowercase English letters.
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
# 1. Brute Force Approach

python

class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        count = 0
        chars = list(s)

        while True:
            temp = chars.copy()

            for ch in target:
                if ch in temp:
                    temp.remove(ch)
                else:
                    return count

            chars = temp
            count += 1

Time Complexity: O(n × k) Space Complexity: O(n)

2. Optimal Approach (Hash Map)

python

class Solution:
    def rearrangeCharacters(self, s: str, target: str) -> int:
        s_freq = {}
        t_freq = {}

        for ch in s:
            s_freq[ch] = s_freq.get(ch, 0) + 1

        for ch in target:
            t_freq[ch] = t_freq.get(ch, 0) + 1

        ans = float('inf')

        for ch in t_freq:
            ans = min(ans, s_freq.get(ch, 0) // t_freq[ch])

        return ans

Time Complexity: O(n + k)

Space Complexity: O(1)
