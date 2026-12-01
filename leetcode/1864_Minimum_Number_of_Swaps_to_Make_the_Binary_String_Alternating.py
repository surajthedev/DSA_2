# Given a binary string s, return the minimum number of character swaps to make it alternating, or -1 if it is impossible.

# The string is called alternating if no two adjacent characters are equal. For example, the strings "010" and "1010" are alternating, while the string "0100" is not.

# Any two characters may be swapped, even if they are not adjacent.



# Example 1:

# Input: s = "111000"
# Output: 1
# Explanation: Swap positions 1 and 4: "111000" -> "101010"
# The string is now alternating.
# Example 2:

# Input: s = "010"
# Output: 0
# Explanation: The string is already alternating, no swaps are needed.
# Example 3:

# Input: s = "1110"
# Output: -1


# Constraints:

# 1 <= s.length <= 1000
# s[i] is either '0' or '1'.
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
# Brute force:
class Solution:
    def minSwaps(self, s: str) -> int:
        n = len(s)
        zeros = s.count('0')
        ones = n - zeros

        if abs(zeros - ones) > 1:
            return -1

        def count_mismatch(start):
            mismatch = 0

            for i in range(n):
                expected = str((start + i) % 2)
                if s[i] != expected:
                    mismatch += 1

            return mismatch // 2

        if zeros == ones:
            return min(count_mismatch(0), count_mismatch(1))

        if zeros > ones:
            return count_mismatch(0)

        return count_mismatch(1)


















# Optimal:
class Solution:
    def minSwaps(self, s: str) -> int:
        n = len(s)
        zeros = s.count('0')
        ones = n - zeros

        if abs(zeros - ones) > 1:
            return -1

        mismatch0 = 0  # Pattern: 010101...
        mismatch1 = 0  # Pattern: 101010...

        for i in range(n):
            if s[i] != str(i % 2):
                mismatch0 += 1
            if s[i] != str(1 - i % 2):
                mismatch1 += 1

        if zeros > ones:
            return mismatch0 // 2
        elif ones > zeros:
            return mismatch1 // 2
        else:
            return min(mismatch0, mismatch1) // 2
