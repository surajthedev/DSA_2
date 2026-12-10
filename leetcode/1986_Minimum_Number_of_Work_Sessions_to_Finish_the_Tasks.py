# There are n tasks assigned to you. The task times are represented as an integer array tasks of length n, where the ith task takes tasks[i] hours to finish. A work session is when you work for at most sessionTime consecutive hours and then take a break.

# You should finish the given tasks in a way that satisfies the following conditions:

# If you start a task in a work session, you must complete it in the same work session.
# You can start a new task immediately after finishing the previous one.
# You may complete the tasks in any order.
# Given tasks and sessionTime, return the minimum number of work sessions needed to finish all the tasks following the conditions above.

# The tests are generated such that sessionTime is greater than or equal to the maximum element in tasks[i].



# Example 1:

# Input: tasks = [1,2,3], sessionTime = 3
# Output: 2
# Explanation: You can finish the tasks in two work sessions.
# - First work session: finish the first and the second tasks in 1 + 2 = 3 hours.
# - Second work session: finish the third task in 3 hours.
# Example 2:

# Input: tasks = [3,1,3,1,1], sessionTime = 8
# Output: 2
# Explanation: You can finish the tasks in two work sessions.
# - First work session: finish all the tasks except the last one in 3 + 1 + 3 + 1 = 8 hours.
# - Second work session: finish the last task in 1 hour.
# Example 3:

# Input: tasks = [1,2,3,4,5], sessionTime = 15
# Output: 1
# Explanation: You can finish all the tasks in one work session.


# Constraints:

# n == tasks.length
# 1 <= n <= 14
# 1 <= tasks[i] <= 10
# max(tasks[i]) <= sessionTime <= 15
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
# ### 1. Brute Force Approach (Backtracking)

python

```python

class Solution:
    def minSessions(self, tasks: List[int], sessionTime: int) -> int:
        tasks.sort(reverse=True)
        sessions = [0] * len(tasks)

        def backtrack(index, count):
            if index == len(tasks):
                return count

            ans = len(tasks)

            for i in range(count):
                if sessions[i] + tasks[index] <= sessionTime:
                    sessions[i] += tasks[index]
                    ans = min(ans, backtrack(index + 1, count))
                    sessions[i] -= tasks[index]

            sessions[count] = tasks[index]
            ans = min(ans, backtrack(index + 1, count + 1))
            sessions[count] = 0

            return ans

        return backtrack(0, 0)
```

### 2. Optimal Approach (Bitmask DP)

O(n × 2ⁿ) Time O(2ⁿ) Space

python

```python

class Solution:
    def minSessions(self, tasks: List[int], sessionTime: int) -> int:
        n = len(tasks)
        total = 1 << n

        dp = [(n + 1, 0)] * total
        dp[0] = (1, 0)

        for mask in range(total):
            sessions, remaining = dp[mask]

            for i in range(n):
                if not (mask & (1 << i)):
                    new_mask = mask | (1 << i)

                    if remaining + tasks[i] <= sessionTime:
                        candidate = (sessions, remaining + tasks[i])
                    else:
                        candidate = (sessions + 1, tasks[i])

                    if candidate < dp[new_mask]:
                        dp[new_mask] = candidate

        return dp[-1][0]
```
