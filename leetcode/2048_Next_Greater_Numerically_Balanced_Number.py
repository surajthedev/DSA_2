# An integer x is numerically balanced if for every digit d in the number x, there are exactly d occurrences of that digit in x.

# Given an integer n, return the smallest numerically balanced number strictly greater than n.



# Example 1:

# Input: n = 1
# Output: 22
# Explanation:
# 22 is numerically balanced since:
# - The digit 2 occurs 2 times.
# It is also the smallest numerically balanced number strictly greater than 1.
# Example 2:

# Input: n = 1000
# Output: 1333
# Explanation:
# 1333 is numerically balanced since:
# - The digit 1 occurs 1 time.
# - The digit 3 occurs 3 times.
# It is also the smallest numerically balanced number strictly greater than 1000.
# Note that 1022 cannot be the answer because 0 appeared more than 0 times.
# Example 3:

# Input: n = 3000
# Output: 3133
# Explanation:
# 3133 is numerically balanced since:
# - The digit 1 occurs 1 time.
# - The digit 3 occurs 3 times.
# It is also the smallest numerically balanced number strictly greater than 3000.


# Constraints:

# 0 <= n <= 106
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
# 1. Brute Force Approach

python


from collections import Counter

class Solution:
    def nextBeautifulNumber(self, n: int) -> int:

        def isBalanced(num):
            freq = Counter(str(num))

            for digit, count in freq.items():
                if int(digit) != count:
                    return False

            return True

        num = n + 1

        while True:
            if isBalanced(num):
                return num

            num += 1


2. Optimal Approach — Precomputed Valid Numbers

O(1) Time | O(1) Spacepython


from itertools import permutations

class Solution:
    def nextBeautifulNumber(self, n: int) -> int:
        valid = []

        digits = "123456789"

        for mask in range(1, 1 << 9):
            selected = []

            for i in range(9):
                if mask & (1 << i):
                    selected.extend([digits[i]] * (i + 1))

            if len(selected) > 7:
                continue

            for p in set(permutations(selected)):
                num = int(''.join(p))
                valid.append(num)

        valid.sort()

        for num in valid:
            if num > n:
                return num

        return -1
