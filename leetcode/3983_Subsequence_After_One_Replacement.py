 # You are given two strings s and t consisting of lowercase English letters.

 # You may choose at most one index in s and replace the character at that index with any lowercase English letter.

 # Return true if it is possible to make s a subsequence of t; otherwise, return false.



 # Example 1:

 # Input: s = "cat", t = "chat"

 # Output: true

 # Explanation:

 # Replace s[1] from 'a' to 'h'. The resulting string is "cht".
 # "cht" is a subsequence of "chat" because we can match 'c', 'h', and 't' in order.
 # Example 2:

 # Input: s = "plane", t = "apple"

 # Output: false

 # Explanation:

 # The characters 'p', 'l', and 'e' can be matched in t, but the remaining characters cannot be matched while preserving the required order.
 # Even after replacing any one character in s, it is impossible to make s a subsequence of t.


 # Constraints:

 # 1 <= s.length, t.length <= 105
 # s and t consist only of lowercase English letters.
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
 #LeetCode expects the method name canMakeSubsequence, not isSubsequence.

 Brute Force

 python

 class Solution:
     def canMakeSubsequence(self, s: str, t: str) -> bool:
         n = len(s)

         for i in range(n):
             for ch in "abcdefghijklmnopqrstuvwxyz":
                 new_s = s[:i] + ch + s[i+1:]

                 j = 0
                 for c in t:
                     if j < n and new_s[j] == c:
                         j += 1

                 if j == n:
                     return True

         j = 0
         for c in t:
             if j < n and s[j] == c:
                 j += 1

         return j == n

 Optimal Approach — O(n + m)

 python

 class Solution:
     def canMakeSubsequence(self, s: str, t: str) -> bool:
         n, m = len(s), len(t)

         left = [-1] * n
         right = [-1] * n

         j = 0
         for i in range(m):
             if j < n and s[j] == t[i]:
                 left[j] = i
                 j += 1

         if j == n:
             return True

         j = n - 1
         for i in range(m - 1, -1, -1):
             if j >= 0 and s[j] == t[i]:
                 right[j] = i
                 j -= 1

         for i in range(n):
             if (i == 0 or left[i - 1] != -1) and \
                (i == n - 1 or right[i + 1] != -1):

                 l = 0 if i == 0 else left[i - 1] + 1
                 r = m - 1 if i == n - 1 else right[i + 1] - 1

                 if l <= r:
                     return True

         return False

 Important: Dono solutions mein function ka naam canMakeSubsequence hi hona chahiye.
