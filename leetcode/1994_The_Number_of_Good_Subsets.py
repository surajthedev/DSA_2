# You are given an integer array nums. We call a subset of nums good if its product can be represented as a product of one or more distinct prime numbers.

# For example, if nums = [1, 2, 3, 4]:
# [2, 3], [1, 2, 3], and [1, 3] are good subsets with products 6 = 2*3, 6 = 2*3, and 3 = 3 respectively.
# [1, 4] and [4] are not good subsets with products 4 = 2*2 and 4 = 2*2 respectively.
# Return the number of different good subsets in nums modulo 109 + 7.

# A subset of nums is any array that can be obtained by deleting some (possibly none or all) elements from nums. Two subsets are different if and only if the chosen indices to delete are different.



# Example 1:

# Input: nums = [1,2,3,4]
# Output: 6
# Explanation: The good subsets are:
# - [1,2]: product is 2, which is the product of distinct prime 2.
# - [1,2,3]: product is 6, which is the product of distinct primes 2 and 3.
# - [1,3]: product is 3, which is the product of distinct prime 3.
# - [2]: product is 2, which is the product of distinct prime 2.
# - [2,3]: product is 6, which is the product of distinct primes 2 and 3.
# - [3]: product is 3, which is the product of distinct prime 3.
# Example 2:

# Input: nums = [4,2,3,15]
# Output: 5
# Explanation: The good subsets are:
# - [2]: product is 2, which is the product of distinct prime 2.
# - [2,3]: product is 6, which is the product of distinct primes 2 and 3.
# - [2,15]: product is 30, which is the product of distinct primes 2, 3, and 5.
# - [3]: product is 3, which is the product of distinct prime 3.
# - [15]: product is 15, which is the product of distinct primes 3 and 5.


# Constraints:

# 1 <= nums.length <= 105
# 1 <= nums[i] <= 30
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
#
#
#
# Brute Force Approach

python

class Solution:
    def numberOfGoodSubsets(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

        from collections import Counter
        freq = Counter(nums)

        ans = 0

        for mask in range(1, 1 << n):
            product = 1

            for i in range(n):
                if mask & (1 << i):
                    product *= nums[i]

            if product == 1:
                continue

            temp = product
            good = True

            for p in primes:
                count = 0
                while temp % p == 0:
                    temp //= p
                    count += 1

                if count > 1:
                    good = False
                    break

            if good and temp == 1:
                ans += 1

        return ans % MOD

class Solution:
    def numberOfGoodSubsets(self, nums: List[int]) -> int:
        MOD = 10**9 + 7

        from collections import Counter
        freq = Counter(nums)

        primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]

        dp = [0] * (1 << 10)
        dp[0] = 1

        for num in range(2, 31):
            if freq[num] == 0:
                continue

            x = num
            mask = 0
            valid = True

            for i, p in enumerate(primes):
                count = 0

                while x % p == 0:
                    x //= p
                    count += 1

                if count > 1:
                    valid = False
                    break

                if count == 1:
                    mask |= (1 << i)

            if not valid:
                continue

            for state in range((1 << 10) - 1, -1, -1):
                if (state & mask) == 0:
                    new_state = state | mask

                    dp[new_state] = (
                        dp[new_state] +
                        dp[state] * freq[num]
                    ) % MOD

        ans = sum(dp[1:]) % MOD

        return ans * pow(2, freq[1], MOD) % MOD
