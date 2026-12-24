# You are given a positive integer num. You may swap any two digits of num that have the same parity (i.e. both odd digits or both even digits).

# Return the largest possible value of num after any number of swaps.



# Example 1:

# Input: num = 1234
# Output: 3412
# Explanation: Swap the digit 3 with the digit 1, this results in the number 3214.
# Swap the digit 2 with the digit 4, this results in the number 3412.
# Note that there may be other sequences of swaps but it can be shown that 3412 is the largest possible number.
# Also note that we may not swap the digit 4 with the digit 1 since they are of different parities.
# Example 2:

# Input: num = 65875
# Output: 87655
# Explanation: Swap the digit 8 with the digit 6, this results in the number 85675.
# Swap the first digit 5 with the digit 7, this results in the number 87655.
# Note that there may be other sequences of swaps but it can be shown that 87655 is the largest possible number.


# Constraints:

# 1 <= num <= 109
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
    def largestInteger(self, num: int) -> int:
        digits = list(str(num))
        n = len(digits)

        for i in range(n):
            for j in range(i + 1, n):
                if int(digits[i]) % 2 == int(digits[j]) % 2:
                    if digits[j] > digits[i]:
                        digits[i], digits[j] = digits[j], digits[i]

        return int("".join(digits))

2. Optimal Solution

python

class Solution:
    def largestInteger(self, num: int) -> int:
        digits = list(str(num))

        odd = sorted([d for d in digits if int(d) % 2], reverse=True)
        even = sorted([d for d in digits if int(d) % 2 == 0], reverse=True)

        i = j = 0
        result = []

        for d in digits:
            if int(d) % 2:
                result.append(odd[i])
                i += 1
            else:
                result.append(even[j])
                j += 1

        return int("".join(result))
