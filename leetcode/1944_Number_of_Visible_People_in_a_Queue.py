# There are n people standing in a queue, and they numbered from 0 to n - 1 in left to right order. You are given an array heights of distinct integers where heights[i] represents the height of the ith person.

# A person can see another person to their right in the queue if everybody in between is shorter than both of them. More formally, the ith person can see the jth person if i < j and min(heights[i], heights[j]) > max(heights[i+1], heights[i+2], ..., heights[j-1]).

# Return an array answer of length n where answer[i] is the number of people the ith person can see to their right in the queue.



# Example 1:



# Input: heights = [10,6,8,5,11,9]
# Output: [3,1,2,1,1,0]
# Explanation:
# Person 0 can see person 1, 2, and 4.
# Person 1 can see person 2.
# Person 2 can see person 3 and 4.
# Person 3 can see person 4.
# Person 4 can see person 5.
# Person 5 can see no one since nobody is to the right of them.
# Example 2:

# Input: heights = [5,1,2,3,10]
# Output: [4,1,1,1,0]


# Constraints:

# n == heights.length
# 1 <= n <= 105
# 1 <= heights[i] <= 105
# All the values of heights are unique.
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
# ### 1. Brute Force – Python

python

```python

class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        n = len(heights)
        ans = [0] * n

        for i in range(n):
            max_height = 0

            for j in range(i + 1, n):
                if heights[j] > max_height:
                    ans[i] += 1
                    max_height = heights[j]

                if heights[j] > heights[i]:
                    break

        return ans
```

Time Complexity: O(n²)

Space Complexity: O(n)

### 2. Optimal – Python (Monotonic Stack)

Optimalpython

```python

class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        n = len(heights)
        ans = [0] * n
        stack = []

        for i in range(n - 1, -1, -1):

            while stack and heights[i] > stack[-1]:
                stack.pop()
                ans[i] += 1

            if stack:
                ans[i] += 1

            stack.append(heights[i])

        return ans
```

Time Complexity: O(n)

Space Complexity: O(n)
