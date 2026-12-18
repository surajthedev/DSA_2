# A parentheses string is a non-empty string consisting only of '(' and ')'. It is valid if any of the following conditions is true:

# It is ().
# It can be written as AB (A concatenated with B), where A and B are valid parentheses strings.
# It can be written as (A), where A is a valid parentheses string.
# You are given a parentheses string s and a string locked, both of length n. locked is a binary string consisting only of '0's and '1's. For each index i of locked,

# If locked[i] is '1', you cannot change s[i].
# But if locked[i] is '0', you can change s[i] to either '(' or ')'.
# Return true if you can make s a valid parentheses string. Otherwise, return false.



# Example 1:


# Input: s = "))()))", locked = "010100"
# Output: true
# Explanation: locked[1] == '1' and locked[3] == '1', so we cannot change s[1] or s[3].
# We change s[0] and s[4] to '(' while leaving s[2] and s[5] unchanged to make s valid.
# Example 2:

# Input: s = "()()", locked = "0000"
# Output: true
# Explanation: We do not need to make any changes because s is already valid.
# Example 3:

# Input: s = ")", locked = "0"
# Output: false
# Explanation: locked permits us to change s[0].
# Changing s[0] to either '(' or ')' will not make s valid.
# Example 4:

# Input: s = "(((())(((())", locked = "111111010111"
# Output: true
# Explanation: locked permits us to change s[6] and s[8].
# We change s[6] and s[8] to ')' to make s valid.


# Constraints:

# n == s.length == locked.length
# 1 <= n <= 105
# s[i] is either '(' or ')'.
# locked[i] is either '0' or '1'.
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
# Brute Force — O(n²) Time, O(n) Space

python

class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        n = len(s)

        if n % 2:
            return False

        dp = {0}

        for i in range(n):
            ndp = set()

            for balance in dp:
                if locked[i] == '0':
                    if balance + 1 <= n:
                        ndp.add(balance + 1)
                    if balance > 0:
                        ndp.add(balance - 1)
                else:
                    if s[i] == '(':
                        ndp.add(balance + 1)
                    elif balance > 0:
                        ndp.add(balance - 1)

            dp = ndp

        return 0 in dp

Optimal — O(n) Time, O(1) Space

python

class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:
        n = len(s)

        if n % 2:
            return False

        low = 0
        high = 0

        for i in range(n):
            if locked[i] == '0':
                low -= 1
                high += 1
            elif s[i] == '(':
                low += 1
                high += 1
            else:
                low -= 1
                high -= 1

            if high < 0:
                return False

            if low < 0:
                low = 0

        return low == 0
