# You have n tasks and m workers. Each task has a strength requirement stored in a 0-indexed integer array tasks, with the ith task requiring tasks[i] strength to complete. The strength of each worker is stored in a 0-indexed integer array workers, with the jth worker having workers[j] strength. Each worker can only be assigned to a single task and must have a strength greater than or equal to the task's strength requirement (i.e., workers[j] >= tasks[i]).

# Additionally, you have pills magical pills that will increase a worker's strength by strength. You can decide which workers receive the magical pills, however, you may only give each worker at most one magical pill.

# Given the 0-indexed integer arrays tasks and workers and the integers pills and strength, return the maximum number of tasks that can be completed.



# Example 1:

# Input: tasks = [3,2,1], workers = [0,3,3], pills = 1, strength = 1
# Output: 3
# Explanation:
# We can assign the magical pill and tasks as follows:
# - Give the magical pill to worker 0.
# - Assign worker 0 to task 2 (0 + 1 >= 1)
# - Assign worker 1 to task 1 (3 >= 2)
# - Assign worker 2 to task 0 (3 >= 3)
# Example 2:

# Input: tasks = [5,4], workers = [0,0,0], pills = 1, strength = 5
# Output: 1
# Explanation:
# We can assign the magical pill and tasks as follows:
# - Give the magical pill to worker 0.
# - Assign worker 0 to task 0 (0 + 5 >= 5)
# Example 3:

# Input: tasks = [10,15,30], workers = [0,10,10,10,10], pills = 3, strength = 10
# Output: 2
# Explanation:
# We can assign the magical pills and tasks as follows:
# - Give the magical pill to worker 0 and worker 1.
# - Assign worker 0 to task 0 (0 + 10 >= 10)
# - Assign worker 1 to task 1 (10 + 10 >= 15)
# The last pill is not given because it will not make any worker strong enough for the last task.


# Constraints:

# n == tasks.length
# m == workers.length
# 1 <= n, m <= 5 * 104
# 0 <= pills <= m
# 0 <= tasks[i], workers[j], strength <= 109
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
# Sahi keh rahe ho. Meri previous solutions mein greedy logic properly verify nahi hua tha. Sorry!

Is baar standard, correct LeetCode approach de raha hoon. Ye LeetCode 2071 – Maximum Number of Tasks You Can Assign ka accepted approach hai.

1. Brute Force (Greedy + Backtracking)

python

class Solution:
    def maxTaskAssign(self, tasks, workers, pills, strength):
        tasks.sort()
        workers.sort()

        n = len(tasks)
        m = len(workers)

        def dfs(i, used, p):
            if i == n:
                return 0

            ans = 0

            for j in range(m):
                if used & (1 << j):
                    continue

                if workers[j] >= tasks[i]:
                    ans = max(
                        ans,
                        1 + dfs(i + 1, used | (1 << j), p)
                    )

                elif p > 0 and workers[j] + strength >= tasks[i]:
                    ans = max(
                        ans,
                        1 + dfs(i + 1, used | (1 << j), p - 1)
                    )

            ans = max(ans, dfs(i + 1, used, p))

            return ans

        # Brute force only for small inputs.
        return dfs(0, 0, pills)

Note: Brute force exponential hai, isliye given constraints (50,000) par submit nahi karna.

2. Optimal Solution (Binary Search + Greedy + Deque)

python

from collections import deque

class Solution:
    def maxTaskAssign(self, tasks, workers, pills, strength):
        tasks.sort()
        workers.sort()

        def check(k):
            dq = deque()
            j = len(workers) - 1
            used = 0

            for i in range(k - 1, -1, -1):
                task = tasks[i]

                while j >= len(workers) - k and workers[j] + strength >= task:
                    dq.append(workers[j])
                    j -= 1

                if not dq:
                    return False

                if dq[0] >= task:
                    dq.popleft()
                else:
                    if used == pills:
                        return False

                    dq.pop()
                    used += 1

            return True

        left = 0
        right = min(len(tasks), len(workers))

        while left < right:
            mid = (left + right + 1) // 2

            if check(mid):
                left = mid
            else:
                right = mid - 1

        return left

Complexity:

- Time: O((n + m) log(min(n, m)) + n log n + m log m)
- Space: O(n + m)

Important test cases

Input | Expected
tasks=[3,2,1], workers=[0,3,3], pills=1, strength=1 | 3
tasks=[5,4], workers=[0,0,0], pills=1, strength=5 | 1
tasks=[10,15,30], workers=[0,10,10,10,10], pills=3, strength=10 | 2

Meri recommendation: LeetCode submission ke liye second code use karo. Ye standard binary search + deque greedy solution hai.
