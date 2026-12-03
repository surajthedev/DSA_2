# You are given a 2D integer array ranges and two integers left and right. Each ranges[i] = [starti, endi] represents an inclusive interval between starti and endi.

# Return true if each integer in the inclusive range [left, right] is covered by at least one interval in ranges. Return false otherwise.

# An integer x is covered by an interval ranges[i] = [starti, endi] if starti <= x <= endi.



# Example 1:

# Input: ranges = [[1,2],[3,4],[5,6]], left = 2, right = 5
# Output: true
# Explanation: Every integer between 2 and 5 is covered:
# - 2 is covered by the first range.
# - 3 and 4 are covered by the second range.
# - 5 is covered by the third range.
# Example 2:

# Input: ranges = [[1,10],[10,20]], left = 21, right = 21
# Output: false
# Explanation: 21 is not covered by any range.


# Constraints:

# 1 <= ranges.length <= 50
# 1 <= starti <= endi <= 50
# 1 <= left <= right <= 50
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
# ### 1. Brute Force Approach

python

```python

class Solution:
    def isCovered(self, ranges, left, right):
        for num in range(left, right + 1):
            covered = False

            for start, end in ranges:
                if start <= num <= end:
                    covered = True
                    break

            if not covered:
                return False

        return True
```

### 2. Optimal Approach (Difference Array)

python

```python

class Solution:
    def isCovered(self, ranges, left, right):
        diff = [0] * 52

        for start, end in ranges:
            diff[start] += 1
            diff[end + 1] -= 1

        count = 0

        for i in range(1, 52):
            count += diff[i]

            if left <= i <= right and count == 0:
                return False

        return True
```
