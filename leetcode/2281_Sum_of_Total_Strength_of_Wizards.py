# As the ruler of a kingdom, you have an army of wizards at your command.

# You are given a 0-indexed integer array strength, where strength[i] denotes the strength of the ith wizard. For a contiguous group of wizards (i.e. the wizards' strengths form a subarray of strength), the total strength is defined as the product of the following two values:

# The strength of the weakest wizard in the group.
# The total of all the individual strengths of the wizards in the group.
# Return the sum of the total strengths of all contiguous groups of wizards. Since the answer may be very large, return it modulo 109 + 7.

# A subarray is a contiguous non-empty sequence of elements within an array.



# Example 1:

# Input: strength = [1,3,1,2]
# Output: 44
# Explanation: The following are all the contiguous groups of wizards:
# - [1] from [1,3,1,2] has a total strength of min([1]) * sum([1]) = 1 * 1 = 1
# - [3] from [1,3,1,2] has a total strength of min([3]) * sum([3]) = 3 * 3 = 9
# - [1] from [1,3,1,2] has a total strength of min([1]) * sum([1]) = 1 * 1 = 1
# - [2] from [1,3,1,2] has a total strength of min([2]) * sum([2]) = 2 * 2 = 4
# - [1,3] from [1,3,1,2] has a total strength of min([1,3]) * sum([1,3]) = 1 * 4 = 4
# - [3,1] from [1,3,1,2] has a total strength of min([3,1]) * sum([3,1]) = 1 * 4 = 4
# - [1,2] from [1,3,1,2] has a total strength of min([1,2]) * sum([1,2]) = 1 * 3 = 3
# - [1,3,1] from [1,3,1,2] has a total strength of min([1,3,1]) * sum([1,3,1]) = 1 * 5 = 5
# - [3,1,2] from [1,3,1,2] has a total strength of min([3,1,2]) * sum([3,1,2]) = 1 * 6 = 6
# - [1,3,1,2] from [1,3,1,2] has a total strength of min([1,3,1,2]) * sum([1,3,1,2]) = 1 * 7 = 7
# The sum of all the total strengths is 1 + 9 + 1 + 4 + 4 + 4 + 3 + 5 + 6 + 7 = 44.
# Example 2:

# Input: strength = [5,4,6]
# Output: 213
# Explanation: The following are all the contiguous groups of wizards:
# - [5] from [5,4,6] has a total strength of min([5]) * sum([5]) = 5 * 5 = 25
# - [4] from [5,4,6] has a total strength of min([4]) * sum([4]) = 4 * 4 = 16
# - [6] from [5,4,6] has a total strength of min([6]) * sum([6]) = 6 * 6 = 36
# - [5,4] from [5,4,6] has a total strength of min([5,4]) * sum([5,4]) = 4 * 9 = 36
# - [4,6] from [5,4,6] has a total strength of min([4,6]) * sum([4,6]) = 4 * 10 = 40
# - [5,4,6] from [5,4,6] has a total strength of min([5,4,6]) * sum([5,4,6]) = 4 * 15 = 60
# The sum of all the total strengths is 25 + 16 + 36 + 36 + 40 + 60 = 213.


# Constraints:

# 1 <= strength.length <= 105
# 1 <= strength[i] <= 109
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
# 1. Brute Force Approach

python

class Solution:
    def totalStrength(self, strength: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(strength)
        ans = 0

        for i in range(n):
            min_val = float('inf')
            total = 0

            for j in range(i, n):
                total += strength[j]
                min_val = min(min_val, strength[j])

                ans = (ans + min_val * total) % MOD

        return ans

Time Complexity: O(n²) Space Complexity: O(1)

2. Optimal Approach (Monotonic Stack + Prefix Sum)

python

class Solution:
    def totalStrength(self, strength: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(strength)

        prefix = [0] * (n + 1)

        for i in range(n):
            prefix[i + 1] = (prefix[i] + strength[i]) % MOD

        prefix2 = [0] * (n + 2)

        for i in range(n + 1):
            prefix2[i + 1] = (prefix2[i] + prefix[i]) % MOD

        stack = []
        ans = 0

        for i in range(n + 1):
            while stack and (i == n or strength[stack[-1]] >= strength[i]):
                mid = stack.pop()

                left = stack[-1] if stack else -1
                right = i

                left_count = mid - left
                right_count = right - mid

                total_right = (
                    prefix2[right + 1] - prefix2[mid + 1]
                ) % MOD

                total_left = (
                    prefix2[mid + 1] - prefix2[left + 1]
                ) % MOD

                total = (
                    total_right * left_count -
                    total_left * right_count
                ) % MOD

                ans = (ans + strength[mid] * total) % MOD

            stack.append(i)

        return ans

Time Complexity: O(n)

Space Complexity: O(n)
