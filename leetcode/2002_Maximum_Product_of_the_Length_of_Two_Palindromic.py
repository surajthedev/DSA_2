# Given a string s, find two disjoint palindromic subsequences of s such that the product of their lengths is maximized. The two subsequences are disjoint if they do not both pick a character at the same index.

# Return the maximum possible product of the lengths of the two palindromic subsequences.

# A subsequence is a string that can be derived from another string by deleting some or no characters without changing the order of the remaining characters. A string is palindromic if it reads the same forward and backward.



# Example 1:

# example-1
# Input: s = "leetcodecom"
# Output: 9
# Explanation: An optimal solution is to choose "ete" for the 1st subsequence and "cdc" for the 2nd subsequence.
# The product of their lengths is: 3 * 3 = 9.
# Example 2:

# Input: s = "bb"
# Output: 1
# Explanation: An optimal solution is to choose "b" (the first character) for the 1st subsequence and "b" (the second character) for the 2nd subsequence.
# The product of their lengths is: 1 * 1 = 1.
# Example 3:

# Input: s = "accbcaxxcxx"
# Output: 25
# Explanation: An optimal solution is to choose "accca" for the 1st subsequence and "xxcxx" for the 2nd subsequence.
# The product of their lengths is: 5 * 5 = 25.


# Constraints:

# 2 <= s.length <= 12
# s consists of lowercase English letters only.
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
# Brute Force Approach — O(3ⁿ)

python

class Solution:
    def maxProduct(self, s: str) -> int:
        n = len(s)
        ans = 0

        def isPalindrome(st):
            return st == st[::-1]

        def dfs(i, a, b):
            nonlocal ans

            if i == n:
                if isPalindrome(a) and isPalindrome(b):
                    ans = max(ans, len(a) * len(b))
                return

            dfs(i + 1, a + s[i], b)
            dfs(i + 1, a, b + s[i])
            dfs(i + 1, a, b)

        dfs(0, "", "")
        return ans

Optimal Approach — Bitmask DP

python

class Solution:
    def maxProduct(self, s: str) -> int:
        n = len(s)
        total = 1 << n

        dp = [0] * total

        for mask in range(1, total):
            st = ""

            for i in range(n):
                if mask & (1 << i):
                    st += s[i]

            if st == st[::-1]:
                dp[mask] = len(st)

        ans = 0

        for mask in range(total):
            other = (total - 1) ^ mask
            ans = max(ans, dp[mask] * dp[other])

        return ans

Complexity:

- Brute Force: O(3ⁿ) time, O(n) recursion space.
- Optimal: O(n × 2ⁿ) time, O(2ⁿ) space.
