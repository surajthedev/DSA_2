# Given an integer num, return three consecutive integers (as a sorted array) that sum to num. If num cannot be expressed as the sum of three consecutive integers, return an empty array.



# Example 1:

# Input: num = 33
# Output: [10,11,12]
# Explanation: 33 can be expressed as 10 + 11 + 12 = 33.
# 10, 11, 12 are 3 consecutive integers, so we return [10, 11, 12].
# Example 2:

# Input: num = 4
# Output: []
# Explanation: There is no way to express 4 as the sum of 3 consecutive integers.


# Constraints:

# 0 <= num <= 1015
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
# Brute Force Approach

python


class Solution:
    def sumOfThree(self, num: int) -> List[int]:
        for i in range(num + 1):
            if i + (i + 1) + (i + 2) == num:
                return [i, i + 1, i + 2]

        return []


Optimal Approach — O(1)

python


class Solution:
    def sumOfThree(self, num: int) -> List[int]:
        if num % 3 != 0:
            return []

        mid = num // 3

        return [mid - 1, mid, mid + 1]
