# You are given an integer array digits, where each element is a digit. The array may contain duplicates.

# You need to find all the unique integers that follow the given requirements:

# The integer consists of the concatenation of three elements from digits in any arbitrary order.
# The integer does not have leading zeros.
# The integer is even.
# For example, if the given digits were [1, 2, 3], integers 132 and 312 follow the requirements.

# Return a sorted array of the unique integers.



# Example 1:

# Input: digits = [2,1,3,0]
# Output: [102,120,130,132,210,230,302,310,312,320]
# Explanation: All the possible integers that follow the requirements are in the output array.
# Notice that there are no odd integers or integers with leading zeros.
# Example 2:

# Input: digits = [2,2,8,8,2]
# Output: [222,228,282,288,822,828,882]
# Explanation: The same digit can be used as many times as it appears in digits.
# In this example, the digit 8 is used twice each time in 288, 828, and 882.
# Example 3:

# Input: digits = [3,7,5]
# Output: []
# Explanation: No even integers can be formed using the given digits.


# Constraints:

# 3 <= digits.length <= 100
# 0 <= digits[i] <= 9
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
# Brute Force — Python

python

class Solution:
    def findEvenNumbers(self, digits: List[int]) -> List[int]:
        ans = set()
        n = len(digits)

        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if i != j and j != k and i != k:
                        if digits[i] != 0 and digits[k] % 2 == 0:
                            num = digits[i] * 100 + digits[j] * 10 + digits[k]
                            ans.add(num)

        return sorted(ans)

Time Complexity: O(n³) Space Complexity: O(1) auxiliary space (excluding output).

Optimal Approach — Python

python

class Solution:
    def findEvenNumbers(self, digits: List[int]) -> List[int]:
        freq = [0] * 10

        for d in digits:
            freq[d] += 1

        ans = []

        for num in range(100, 1000, 2):
            a = num // 100
            b = (num // 10) % 10
            c = num % 10

            need = [0] * 10
            need[a] += 1
            need[b] += 1
            need[c] += 1

            if all(need[i] <= freq[i] for i in range(10)):
                ans.append(num)

        return ans

Time Complexity: O(n + 900 × 10) = O(n) Space Complexity: O(1)
