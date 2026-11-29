# You are given two integers, m and k, and a stream of integers. You are tasked to implement a data structure that calculates the MKAverage for the stream.

# The MKAverage can be calculated using these steps:

# If the number of the elements in the stream is less than m you should consider the MKAverage to be -1. Otherwise, copy the last m elements of the stream to a separate container.
# Remove the smallest k elements and the largest k elements from the container.
# Calculate the average value for the rest of the elements rounded down to the nearest integer.
# Implement the MKAverage class:

# MKAverage(int m, int k) Initializes the MKAverage object with an empty stream and the two integers m and k.
# void addElement(int num) Inserts a new element num into the stream.
# int calculateMKAverage() Calculates and returns the MKAverage for the current stream rounded down to the nearest integer.


# Example 1:

# Input
# ["MKAverage", "addElement", "addElement", "calculateMKAverage", "addElement", "calculateMKAverage", "addElement", "addElement", "addElement", "calculateMKAverage"]
# [[3, 1], [3], [1], [], [10], [], [5], [5], [5], []]
# Output
# [null, null, null, -1, null, 3, null, null, null, 5]

# Explanation
# MKAverage obj = new MKAverage(3, 1);
# obj.addElement(3);        // current elements are [3]
# obj.addElement(1);        // current elements are [3,1]
# obj.calculateMKAverage(); // return -1, because m = 3 and only 2 elements exist.
# obj.addElement(10);       // current elements are [3,1,10]
# obj.calculateMKAverage(); // The last 3 elements are [3,1,10].
#                           // After removing smallest and largest 1 element the container will be [3].
#                           // The average of [3] equals 3/1 = 3, return 3
# obj.addElement(5);        // current elements are [3,1,10,5]
# obj.addElement(5);        // current elements are [3,1,10,5,5]
# obj.addElement(5);        // current elements are [3,1,10,5,5,5]
# obj.calculateMKAverage(); // The last 3 elements are [5,5,5].
#                           // After removing smallest and largest 1 element the container will be [5].
#                           // The average of [5] equals 5/1 = 5, return 5


# Constraints:

# 3 <= m <= 105
# 1 < k*2 < m
# 1 <= num <= 105
# At most 105 calls will be made to addElement and calculateMKAverage.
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
# ### 1. Brute Force Approach (Sorting)

python

```python

from collections import deque

class MKAverage:

    def __init__(self, m: int, k: int):
        self.m = m
        self.k = k
        self.stream = deque()

    def addElement(self, num: int) -> None:
        self.stream.append(num)

        if len(self.stream) > self.m:
            self.stream.popleft()

    def calculateMKAverage(self) -> int:
        if len(self.stream) < self.m:
            return -1

        arr = sorted(self.stream)

        arr = arr[self.k:self.m - self.k]

        return sum(arr) // len(arr)
```

Time Complexity:

- `addElement`: $O(1)$
- `calculateMKAverage`: $O(m \log m)$

Space Complexity: $O(m)$

### 2. Optimal Approach (Three Sorted Lists + Sliding Window)

Optimalpython

```python

from collections import deque
from sortedcontainers import SortedList

class MKAverage:

    def __init__(self, m: int, k: int):
        self.m = m
        self.k = k

        self.window = deque()

        self.low = SortedList()
        self.mid = SortedList()
        self.high = SortedList()

        self.mid_sum = 0

    def addElement(self, num: int) -> None:

        self.window.append(num)

        if len(self.window) <= self.m:
            if len(self.window) < self.m:
                return

            arr = sorted(self.window)

            self.low = SortedList(arr[:self.k])
            self.mid = SortedList(arr[self.k:self.m-self.k])
            self.high = SortedList(arr[self.m-self.k:])

            self.mid_sum = sum(self.mid)
            return

        old = self.window.popleft()

        if old in self.low:
            self.low.remove(old)
        elif old in self.mid:
            self.mid.remove(old)
            self.mid_sum -= old
        else:
            self.high.remove(old)

        if num <= self.low[-1]:
            self.low.add(num)
        elif num >= self.high[0]:
            self.high.add(num)
        else:
            self.mid.add(num)
            self.mid_sum += num

        while len(self.low) > self.k:
            x = self.low.pop()
            self.mid.add(x)
            self.mid_sum += x

        while len(self.low) < self.k:
            x = self.mid.pop(0)
            self.low.add(x)
            self.mid_sum -= x

        while len(self.high) > self.k:
            x = self.high.pop(0)
            self.mid.add(x)
            self.mid_sum += x

        while len(self.high) < self.k:
            x = self.mid.pop()
            self.high.add(x)
            self.mid_sum -= x

    def calculateMKAverage(self) -> int:
        if len(self.window) < self.m:
            return -1

        return self.mid_sum // (self.m - 2 * self.k)
```

Time Complexity:

- `addElement`: $O(\log m)$
- `calculateMKAverage`: $O(1)$

Space Complexity: $O(m)$

Note: Optimal solution uses `SortedList` from `sortedcontainers`.
