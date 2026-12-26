# A concert hall has n rows numbered from 0 to n - 1, each with m seats, numbered from 0 to m - 1. You need to design a ticketing system that can allocate seats in the following cases:

# If a group of k spectators can sit together in a row.
# If every member of a group of k spectators can get a seat. They may or may not sit together.
# Note that the spectators are very picky. Hence:

# They will book seats only if each member of their group can get a seat with row number less than or equal to maxRow. maxRow can vary from group to group.
# In case there are multiple rows to choose from, the row with the smallest number is chosen. If there are multiple seats to choose in the same row, the seat with the smallest number is chosen.
# Implement the BookMyShow class:

# BookMyShow(int n, int m) Initializes the object with n as number of rows and m as number of seats per row.
# int[] gather(int k, int maxRow) Returns an array of length 2 denoting the row and seat number (respectively) of the first seat being allocated to the k members of the group, who must sit together. In other words, it returns the smallest possible r and c such that all [c, c + k - 1] seats are valid and empty in row r, and r <= maxRow. Returns [] in case it is not possible to allocate seats to the group.
# boolean scatter(int k, int maxRow) Returns true if all k members of the group can be allocated seats in rows 0 to maxRow, who may or may not sit together. If the seats can be allocated, it allocates k seats to the group with the smallest row numbers, and the smallest possible seat numbers in each row. Otherwise, returns false.


# Example 1:

# Input
# ["BookMyShow", "gather", "gather", "scatter", "scatter"]
# [[2, 5], [4, 0], [2, 0], [5, 1], [5, 1]]
# Output
# [null, [0, 0], [], true, false]

# Explanation
# BookMyShow bms = new BookMyShow(2, 5); // There are 2 rows with 5 seats each
# bms.gather(4, 0); // return [0, 0]
#                   // The group books seats [0, 3] of row 0.
# bms.gather(2, 0); // return []
#                   // There is only 1 seat left in row 0,
#                   // so it is not possible to book 2 consecutive seats.
# bms.scatter(5, 1); // return True
#                    // The group books seat 4 of row 0 and seats [0, 3] of row 1.
# bms.scatter(5, 1); // return False
#                    // There is only one seat left in the hall.


# Constraints:

# 1 <= n <= 5 * 104
# 1 <= m, k <= 109
# 0 <= maxRow <= n - 1
# At most 5 * 104 calls in total will be made to gather and scatter.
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

class BookMyShow:

    def __init__(self, n: int, m: int):
        self.n = n
        self.m = m
        self.seats = [0] * n

    def gather(self, k: int, maxRow: int) -> List[int]:
        for i in range(maxRow + 1):
            if self.m - self.seats[i] >= k:
                start = self.seats[i]
                self.seats[i] += k
                return [i, start]

        return []

    def scatter(self, k: int, maxRow: int) -> bool:
        available = 0

        for i in range(maxRow + 1):
            available += self.m - self.seats[i]

        if available < k:
            return False

        for i in range(maxRow + 1):
            take = min(k, self.m - self.seats[i])
            self.seats[i] += take
            k -= take

            if k == 0:
                break

        return True

Time Complexity:

- gather(): O(n)
- scatter(): O(n)

Space Complexity: O(n)

2. Optimal Approach (Segment Tree)

python

class BookMyShow:

    def __init__(self, n: int, m: int):
        self.n = n
        self.m = m
        self.remaining = [m] * n

        self.maxTree = [0] * (4 * n)
        self.sumTree = [0] * (4 * n)

        self._build(1, 0, n - 1)

    def _build(self, node, start, end):
        if start == end:
            self.maxTree[node] = self.m
            self.sumTree[node] = self.m
            return

        mid = (start + end) // 2

        self._build(node * 2, start, mid)
        self._build(node * 2 + 1, mid + 1, end)

        self._updateNode(node)

    def _updateNode(self, node):
        self.maxTree[node] = max(
            self.maxTree[node * 2],
            self.maxTree[node * 2 + 1]
        )

        self.sumTree[node] = (
            self.sumTree[node * 2] +
            self.sumTree[node * 2 + 1]
        )

    def _update(self, node, start, end, idx, value):
        if start == end:
            self.maxTree[node] = value
            self.sumTree[node] = value
            return

        mid = (start + end) // 2

        if idx <= mid:
            self._update(node * 2, start, mid, idx, value)
        else:
            self._update(node * 2 + 1, mid + 1, end, idx, value)

        self._updateNode(node)

    def _queryMax(self, node, start, end, l, r):
        if start > r or end < l:
            return 0

        if l <= start and end <= r:
            return self.maxTree[node]

        mid = (start + end) // 2

        return max(
            self._queryMax(node * 2, start, mid, l, r),
            self._queryMax(node * 2 + 1, mid + 1, end, l, r)
        )

    def _querySum(self, node, start, end, l, r):
        if start > r or end < l:
            return 0

        if l <= start and end <= r:
            return self.sumTree[node]

        mid = (start + end) // 2

        return (
            self._querySum(node * 2, start, mid, l, r) +
            self._querySum(node * 2 + 1, mid + 1, end, l, r)
        )

    def _find(self, node, start, end, k, maxRow):
        if start > maxRow or self.maxTree[node] < k:
            return -1

        if start == end:
            return start

        mid = (start + end) // 2

        left = self._find(node * 2, start, mid, k, maxRow)

        if left != -1:
            return left

        return self._find(node * 2 + 1, mid + 1, end, k, maxRow)

    def gather(self, k: int, maxRow: int) -> List[int]:
        row = self._find(1, 0, self.n - 1, k, maxRow)

        if row == -1:
            return []

        seat = self.m - self.remaining[row]
        self.remaining[row] -= k

        self._update(1, 0, self.n - 1, row, self.remaining[row])

        return [row, seat]

    def scatter(self, k: int, maxRow: int) -> bool:
        available = self._querySum(
            1, 0, self.n - 1, 0, maxRow
        )

        if available < k:
            return False

        for row in range(maxRow + 1):
            if k == 0:
                break

            if self.remaining[row] == 0:
                continue

            take = min(k, self.remaining[row])

            self.remaining[row] -= take
            k -= take

            self._update(
                1, 0, self.n - 1, row, self.remaining[row]
            )

        return True

Time Complexity:

- gather(): O(log n)
- scatter(): O(n log n) worst case
- Space Complexity: O(n)
