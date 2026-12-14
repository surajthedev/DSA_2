# You are given a 0-indexed 2D integer array of events where events[i] = [startTimei, endTimei, valuei]. The ith event starts at startTimei and ends at endTimei, and if you attend this event, you will receive a value of valuei. You can choose at most two non-overlapping events to attend such that the sum of their values is maximized.

# Return this maximum sum.

# Note that the start time and end time is inclusive: that is, you cannot attend two events where one of them starts and the other ends at the same time. More specifically, if you attend an event with end time t, the next event must start at or after t + 1.



# Example 1:


# Input: events = [[1,3,2],[4,5,2],[2,4,3]]
# Output: 4
# Explanation: Choose the green events, 0 and 1 for a sum of 2 + 2 = 4.
# Example 2:

# Example 1 Diagram
# Input: events = [[1,3,2],[4,5,2],[1,5,5]]
# Output: 5
# Explanation: Choose event 2 for a sum of 5.
# Example 3:


# Input: events = [[1,5,3],[1,5,1],[6,6,5]]
# Output: 8
# Explanation: Choose events 0 and 2 for a sum of 3 + 5 = 8.


# Constraints:

# 2 <= events.length <= 105
# events[i].length == 3
# 1 <= startTimei <= endTimei <= 109
# 1 <= valuei <= 106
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
# 1. Brute Force Approach

python


from typing import List

class Solution:
    def maxTwoEvents(self, events: List[List[int]]) -> int:
        n = len(events)
        ans = 0

        for i in range(n):
            ans = max(ans, events[i][2])

            for j in range(i + 1, n):
                if events[i][1] < events[j][0] or events[j][1] < events[i][0]:
                    ans = max(ans, events[i][2] + events[j][2])

        return ans


2. Optimal Approach — Sorting + Binary Search + Suffix Maximum

O(n log n) Time | O(n) Spacepython


from typing import List
import bisect

class Solution:
    def maxTwoEvents(self, events: List[List[int]]) -> int:
        events.sort()

        n = len(events)

        starts = [event[0] for event in events]

        suffix = [0] * n

        suffix[-1] = events[-1][2]

        for i in range(n - 2, -1, -1):
            suffix[i] = max(suffix[i + 1], events[i][2])

        ans = 0

        for start, end, value in events:
            idx = bisect.bisect_right(starts, end)

            ans = max(ans, value)

            if idx < n:
                ans = max(ans, value + suffix[idx])

        return ans
