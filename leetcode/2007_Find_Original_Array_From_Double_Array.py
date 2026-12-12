# An integer array original is transformed into a doubled array changed by appending twice the value of every element in original, and then randomly shuffling the resulting array.

# Given an array changed, return original if changed is a doubled array. If changed is not a doubled array, return an empty array. The elements in original may be returned in any order.



# Example 1:

# Input: changed = [1,3,4,2,6,8]
# Output: [1,3,4]
# Explanation: One possible original array could be [1,3,4]:
# - Twice the value of 1 is 1 * 2 = 2.
# - Twice the value of 3 is 3 * 2 = 6.
# - Twice the value of 4 is 4 * 2 = 8.
# Other original arrays could be [4,3,1] or [3,1,4].
# Example 2:

# Input: changed = [6,3,0,1]
# Output: []
# Explanation: changed is not a doubled array.
# Example 3:

# Input: changed = [1]
# Output: []
# Explanation: changed is not a doubled array.


# Constraints:

# 1 <= changed.length <= 105
# 0 <= changed[i] <= 105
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
# 1. Brute Force Approach — O(n²)

python

class Solution:
    def findOriginalArray(self, changed: List[int]) -> List[int]:
        if len(changed) % 2 != 0:
            return []

        arr = changed[:]
        ans = []

        while arr:
            num = arr.pop(0)

            if num * 2 not in arr:
                return []

            arr.remove(num * 2)
            ans.append(num)

        return ans

2. Optimal Approach — O(n log n)

python

from collections import Counter

class Solution:
    def findOriginalArray(self, changed: List[int]) -> List[int]:
        if len(changed) % 2 != 0:
            return []

        freq = Counter(changed)
        ans = []

        for num in sorted(freq):
            if freq[num] == 0:
                continue

            if num == 0:
                if freq[num] % 2 != 0:
                    return []

                ans.extend([0] * (freq[num] // 2))
                freq[num] = 0
                continue

            if freq[2 * num] < freq[num]:
                return []

            ans.extend([num] * freq[num])
            freq[2 * num] -= freq[num]
            freq[num] = 0

        return ans
