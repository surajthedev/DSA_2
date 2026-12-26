# Given an empty set of intervals, implement a data structure that can:

# Add an interval to the set of intervals.
# Count the number of integers that are present in at least one interval.
# Implement the CountIntervals class:

# CountIntervals() Initializes the object with an empty set of intervals.
# void add(int left, int right) Adds the interval [left, right] to the set of intervals.
# int count() Returns the number of integers that are present in at least one interval.
# Note that an interval [left, right] denotes all the integers x where left <= x <= right.



# Example 1:

# Input
# ["CountIntervals", "add", "add", "count", "add", "count"]
# [[], [2, 3], [7, 10], [], [5, 8], []]
# Output
# [null, null, null, 6, null, 8]

# Explanation
# CountIntervals countIntervals = new CountIntervals(); // initialize the object with an empty set of intervals.
# countIntervals.add(2, 3);  // add [2, 3] to the set of intervals.
# countIntervals.add(7, 10); // add [7, 10] to the set of intervals.
# countIntervals.count();    // return 6
#                            // the integers 2 and 3 are present in the interval [2, 3].
#                            // the integers 7, 8, 9, and 10 are present in the interval [7, 10].
# countIntervals.add(5, 8);  // add [5, 8] to the set of intervals.
# countIntervals.count();    // return 8
#                            // the integers 2 and 3 are present in the interval [2, 3].
#                            // the integers 5 and 6 are present in the interval [5, 8].
#                            // the integers 7 and 8 are present in the intervals [5, 8] and [7, 10].
#                            // the integers 9 and 10 are present in the interval [7, 10].


# Constraints:

# 1 <= left <= right <= 109
# At most 105 calls in total will be made to add and count.
# At least one call will be made to count.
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
# 1. Brute Force Approach (Set)

python

class CountIntervals:

    def __init__(self):
        self.seen = set()

    def add(self, left: int, right: int) -> None:
        for i in range(left, right + 1):
            self.seen.add(i)

    def count(self) -> int:
        return len(self.seen)

Time Complexity:

- add(): O(right - left + 1)
- count(): O(1)

Space Complexity: O(number of unique integers)

2. Optimal Approach (Sorted Intervals + Mergin
class Node:
    def __init__(self):
        self.left = None
        self.right = None
        self.covered = 0
        self.full = False


class CountIntervals:

    def __init__(self):
        self.root = Node()

    def add(self, left: int, right: int) -> None:
        self._add(self.root, 1, 10**9, left, right)

    def _add(self, node, start, end, left, right):
        if node.full:
            return

        if left <= start and end <= right:
            node.covered = end - start + 1
            node.full = True
            node.left = None
            node.right = None
            return

        mid = (start + end) // 2

        if node.left is None:
            node.left = Node()

        if node.right is None:
            node.right = Node()

        if left <= mid:
            self._add(node.left, start, mid, left, right)

        if right > mid:
            self._add(node.right, mid + 1, end, left, right)

        node.covered = node.left.covered + node.right.covered
        node.full = node.covered == end - start + 1

    def count(self) -> int:
        return self.root.covered
