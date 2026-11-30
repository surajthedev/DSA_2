# You want to build n new buildings in a city. The new buildings will be built in a line and are labeled from 1 to n.

# However, there are city restrictions on the heights of the new buildings:

# The height of each building must be a non-negative integer.
# The height of the first building must be 0.
# The height difference between any two adjacent buildings cannot exceed 1.
# Additionally, there are city restrictions on the maximum height of specific buildings. These restrictions are given as a 2D integer array restrictions where restrictions[i] = [idi, maxHeighti] indicates that building idi must have a height less than or equal to maxHeighti.

# It is guaranteed that each building will appear at most once in restrictions, and building 1 will not be in restrictions.

# Return the maximum possible height of the tallest building.



# Example 1:


# Input: n = 5, restrictions = [[2,1],[4,1]]
# Output: 2
# Explanation: The green area in the image indicates the maximum allowed height for each building.
# We can build the buildings with heights [0,1,2,1,2], and the tallest building has a height of 2.
# Example 2:


# Input: n = 6, restrictions = []
# Output: 5
# Explanation: The green area in the image indicates the maximum allowed height for each building.
# We can build the buildings with heights [0,1,2,3,4,5], and the tallest building has a height of 5.
# Example 3:


# Input: n = 10, restrictions = [[5,3],[2,5],[7,4],[10,3]]
# Output: 5
# Explanation: The green area in the image indicates the maximum allowed height for each building.
# We can build the buildings with heights [0,1,2,3,3,4,4,5,4,3], and the tallest building has a height of 5.


# Constraints:

# 2 <= n <= 109
# 0 <= restrictions.length <= min(n - 1, 105)
# 2 <= idi <= n
# idi is unique.
# 0 <= maxHeighti <= 109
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
# ## 1. Brute Force Approach

python

```python

class Solution:
    def maxBuilding(self, n: int, restrictions: List[List[int]]) -> int:
        limits = [n - 1] * (n + 1)
        limits[1] = 0

        for idx, height in restrictions:
            limits[idx] = height

        for i in range(2, n + 1):
            limits[i] = min(limits[i], limits[i - 1] + 1)

        for i in range(n - 1, 0, -1):
            limits[i] = min(limits[i], limits[i + 1] + 1)

        return max(limits)
```

## 2. Optimal Approach (Sorting + Greedy)

Optimalpython

```python

class Solution:
    def maxBuilding(self, n: int, restrictions: List[List[int]]) -> int:
        restrictions.append([1, 0])
        restrictions.sort()

        for i in range(1, len(restrictions)):
            prev_id, prev_height = restrictions[i - 1]
            curr_id, curr_height = restrictions[i]

            restrictions[i][1] = min(
                curr_height,
                prev_height + curr_id - prev_id
            )

        ans = 0

        for i in range(len(restrictions) - 1, 0, -1):
            curr_id, curr_height = restrictions[i]
            prev_id, prev_height = restrictions[i - 1]

            restrictions[i - 1][1] = min(
                prev_height,
                curr_height + curr_id - prev_id
            )

        for i in range(1, len(restrictions)):
            prev_id, prev_height = restrictions[i - 1]
            curr_id, curr_height = restrictions[i]

            distance = curr_id - prev_id

            peak = (prev_height + curr_height + distance) // 2

            ans = max(ans, peak)

        ans = max(ans, restrictions[-1][1] + n - restrictions[-1][0])

        return ans
```

## Complexity

| Approach | Time Complexity | Space Complexity |
| --- | --- | --- |
| Brute Force | O(n + r log r) | O(n) |
| Optimal | O(r log r) | O(r) |

- `n` = number of buildings.
- `r` = number of restrictions.
