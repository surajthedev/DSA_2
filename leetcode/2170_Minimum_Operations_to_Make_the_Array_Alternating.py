# You are given a 0-indexed array nums consisting of n positive integers.

# The array nums is called alternating if:

# nums[i - 2] == nums[i], where 2 <= i <= n - 1.
# nums[i - 1] != nums[i], where 1 <= i <= n - 1.
# In one operation, you can choose an index i and change nums[i] into any positive integer.

# Return the minimum number of operations required to make the array alternating.



# Example 1:

# Input: nums = [3,1,3,2,4,3]
# Output: 3
# Explanation:
# One way to make the array alternating is by converting it to [3,1,3,1,3,1].
# The number of operations required in this case is 3.
# It can be proven that it is not possible to make the array alternating in less than 3 operations.
# Example 2:

# Input: nums = [1,2,2,2,2]
# Output: 2
# Explanation:
# One way to make the array alternating is by converting it to [1,2,1,2,1].
# The number of operations required in this case is 2.
# Note that the array cannot be converted to [2,2,2,2,2] because in this case nums[0] == nums[1] which violates the conditions of an alternating array.


# Constraints:

# 1 <= nums.length <= 105
# 1 <= nums[i] <= 105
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
    def minimumOperations(self, nums: List[int]) -> int:
        n = len(nums)
        ans = n

        from collections import Counter

        even = Counter(nums[::2])
        odd = Counter(nums[1::2])

        for x in range(1, 100002):
            for y in range(1, 100002):
                if x != y:
                    operations = (
                        len(nums[::2]) - even[x] +
                        len(nums[1::2]) - odd[y]
                    )
                    ans = min(ans, operations)

        return ans


Optimal Approach — O(n)


class Solution:
    def minimumOperations(self, nums: List[int]) -> int:
        from collections import Counter

        if len(nums) == 1:
            return 0

        even = Counter(nums[::2])
        odd = Counter(nums[1::2])

        even_top = even.most_common(2)
        odd_top = odd.most_common(2)

        e1, ec1 = even_top[0]
        e2, ec2 = even_top[1] if len(even_top) > 1 else (None, 0)

        o1, oc1 = odd_top[0]
        o2, oc2 = odd_top[1] if len(odd_top) > 1 else (None, 0)

        n = len(nums)

        if e1 != o1:
            return n - ec1 - oc1

        return min(
            n - ec1 - oc2,
            n - ec2 - oc1
        )
