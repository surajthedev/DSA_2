# You are given a string s consisting only of lowercase English letters.

# In one move, you can select any two adjacent characters of s and swap them.

# Return the minimum number of moves needed to make s a palindrome.

# Note that the input will be generated such that s can always be converted to a palindrome.



# Example 1:

# Input: s = "aabb"
# Output: 2
# Explanation:
# We can obtain two palindromes from s, "abba" and "baab".
# - We can obtain "abba" from s in 2 moves: "aabb" -> "abab" -> "abba".
# - We can obtain "baab" from s in 2 moves: "aabb" -> "abab" -> "baab".
# Thus, the minimum number of moves needed to make s a palindrome is 2.
# Example 2:

# Input: s = "letelt"
# Output: 2
# Explanation:
# One of the palindromes we can obtain from s in 2 moves is "lettel".
# One of the ways we can obtain it is "letelt" -> "letetl" -> "lettel".
# Other palindromes such as "tleelt" can also be obtained in 2 moves.
# It can be shown that it is not possible to obtain a palindrome in less than 2 moves.


# Constraints:

# 1 <= s.length <= 2000
# s consists only of lowercase English letters.
# s can be converted to a palindrome using a finite number of moves.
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
# Brute Force Approach (Greedy + Adjacent Swaps)

python


class Solution:
    def minMovesToMakePalindrome(self, s: str) -> int:
        s = list(s)
        moves = 0

        while s:
            left = 0
            right = len(s) - 1

            while left < right and s[left] != s[right]:
                right -= 1

            if left == right:
                moves += len(s) // 2
                s.pop(left)
            else:
                while right < len(s) - 1:
                    s[right], s[right + 1] = s[right + 1], s[right]
                    moves += 1
                    right += 1

                s.pop()
                s.pop(0)

        return moves


Optimal Approach (Greedy + Two Pointers)

python


class Solution:
    def minMovesToMakePalindrome(self, s: str) -> int:
        s = list(s)
        moves = 0

        i = 0
        j = len(s) - 1

        while i < j:
            k = j

            while k > i and s[k] != s[i]:
                k -= 1

            if k == i:
                s[i], s[i + 1] = s[i + 1], s[i]
                moves += 1
            else:
                while k < j:
                    s[k], s[k + 1] = s[k + 1], s[k]
                    moves += 1
                    k += 1

                i += 1
                j -= 1

        return moves
