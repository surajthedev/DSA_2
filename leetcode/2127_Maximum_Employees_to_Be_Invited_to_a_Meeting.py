# A company is organizing a meeting and has a list of n employees, waiting to be invited. They have arranged for a large circular table, capable of seating any number of employees.

# The employees are numbered from 0 to n - 1. Each employee has a favorite person and they will attend the meeting only if they can sit next to their favorite person at the table. The favorite person of an employee is not themself.

# Given a 0-indexed integer array favorite, where favorite[i] denotes the favorite person of the ith employee, return the maximum number of employees that can be invited to the meeting.



# Example 1:


# Input: favorite = [2,2,1,2]
# Output: 3
# Explanation:
# The above figure shows how the company can invite employees 0, 1, and 2, and seat them at the round table.
# All employees cannot be invited because employee 2 cannot sit beside employees 0, 1, and 3, simultaneously.
# Note that the company can also invite employees 1, 2, and 3, and give them their desired seats.
# The maximum number of employees that can be invited to the meeting is 3.
# Example 2:

# Input: favorite = [1,2,0]
# Output: 3
# Explanation:
# Each employee is the favorite person of at least one other employee, and the only way the company can invite them is if they invite every employee.
# The seating arrangement will be the same as that in the figure given in example 1:
# - Employee 0 will sit between employees 2 and 1.
# - Employee 1 will sit between employees 0 and 2.
# - Employee 2 will sit between employees 1 and 0.
# The maximum number of employees that can be invited to the meeting is 3.
# Example 3:


# Input: favorite = [3,0,1,4,1]
# Output: 4
# Explanation:
# The above figure shows how the company will invite employees 0, 1, 3, and 4, and seat them at the round table.
# Employee 2 cannot be invited because the two spots next to their favorite employee 1 are taken.
# So the company leaves them out of the meeting.
# The maximum number of employees that can be invited to the meeting is 4.


# Constraints:

# n == favorite.length
# 2 <= n <= 105
# 0 <= favorite[i] <= n - 1
# favorite[i] != i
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
# Brute Force — O(n²) Time

python

class Solution:
    def maximumInvitations(self, favorite: List[int]) -> int:
        n = len(favorite)
        ans = 0

        for start in range(n):
            visited = {}
            curr = start
            length = 0

            while curr not in visited:
                visited[curr] = length
                curr = favorite[curr]
                length += 1

            cycle_length = length - visited[curr]

            if cycle_length == length:
                ans = max(ans, cycle_length)

        return ans

Optimal — O(n) Time, O(n) Space

python

from collections import deque

class Solution:
    def maximumInvitations(self, favorite: List[int]) -> int:
        n = len(favorite)

        indegree = [0] * n
        depth = [0] * n

        for i in range(n):
            indegree[favorite[i]] += 1

        q = deque()

        for i in range(n):
            if indegree[i] == 0:
                q.append(i)

        while q:
            node = q.popleft()
            nxt = favorite[node]

            depth[nxt] = max(depth[nxt], depth[node] + 1)

            indegree[nxt] -= 1

            if indegree[nxt] == 0:
                q.append(nxt)

        max_cycle = 0
        pair_sum = 0

        for i in range(n):
            if indegree[i] > 0:
                length = 0
                curr = i

                while indegree[curr] > 0:
                    indegree[curr] = 0
                    length += 1
                    curr = favorite[curr]

                if length == 2:
                    pair_sum += 2 + depth[i] + depth[favorite[i]]
                else:
                    max_cycle = max(max_cycle, length)

        return max(max_cycle, pair_sum)
