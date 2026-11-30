# You are given a string num, representing a large integer, and an integer k.

# We call some integer wonderful if it is a permutation of the digits in num and is greater in value than num. There can be many wonderful integers. However, we only care about the smallest-valued ones.

# For example, when num = "5489355142":
# The 1st smallest wonderful integer is "5489355214".
# The 2nd smallest wonderful integer is "5489355241".
# The 3rd smallest wonderful integer is "5489355412".
# The 4th smallest wonderful integer is "5489355421".
# Return the minimum number of adjacent digit swaps that needs to be applied to num to reach the kth smallest wonderful integer.

# The tests are generated in such a way that kth smallest wonderful integer exists.



# Example 1:

# Input: num = "5489355142", k = 4
# Output: 2
# Explanation: The 4th smallest wonderful number is "5489355421". To get this number:
# - Swap index 7 with index 8: "5489355142" -> "5489355412"
# - Swap index 8 with index 9: "5489355412" -> "5489355421"
# Example 2:

# Input: num = "11112", k = 4
# Output: 4
# Explanation: The 4th smallest wonderful number is "21111". To get this number:
# - Swap index 3 with index 4: "11112" -> "11121"
# - Swap index 2 with index 3: "11121" -> "11211"
# - Swap index 1 with index 2: "11211" -> "12111"
# - Swap index 0 with index 1: "12111" -> "21111"
# Example 3:

# Input: num = "00123", k = 1
# Output: 1
# Explanation: The 1st smallest wonderful number is "00132". To get this number:
# - Swap index 3 with index 4: "00123" -> "00132"


# Constraints:

# 2 <= num.length <= 1000
# 1 <= k <= 1000
# num only consists of digits.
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
# ## 1. Brute Force Approach (Next Permutation + Adjacent Swaps)

python

```python

class Solution:
    def getMinSwaps(self, num: str, k: int) -> int:
        arr = list(num)

        def nextPermutation(arr):
            i = len(arr) - 2

            while i >= 0 and arr[i] >= arr[i + 1]:
                i -= 1

            if i >= 0:
                j = len(arr) - 1

                while arr[j] <= arr[i]:
                    j -= 1

                arr[i], arr[j] = arr[j], arr[i]

            arr[i + 1:] = reversed(arr[i + 1:])

        for _ in range(k):
            nextPermutation(arr)

        target = arr[:]
        arr = list(num)

        swaps = 0

        for i in range(len(arr)):
            j = i

            while arr[j] != target[i]:
                j += 1

            while j > i:
                arr[j], arr[j - 1] = arr[j - 1], arr[j]
                swaps += 1
                j -= 1

        return swaps
```

## 2. Optimal Approach (Next Permutation + Greedy)

Optimalpython

```python

class Solution:
    def getMinSwaps(self, num: str, k: int) -> int:
        arr = list(num)
        n = len(arr)

        for _ in range(k):
            i = n - 2

            while i >= 0 and arr[i] >= arr[i + 1]:
                i -= 1

            j = n - 1

            while arr[j] <= arr[i]:
                j -= 1

            arr[i], arr[j] = arr[j], arr[i]
            arr[i + 1:] = reversed(arr[i + 1:])

        target = arr
        arr = list(num)

        swaps = 0

        for i in range(n):
            if arr[i] == target[i]:
                continue

            j = i + 1

            while arr[j] != target[i]:
                j += 1

            while j > i:
                arr[j], arr[j - 1] = arr[j - 1], arr[j]
                swaps += 1
                j -= 1

        return swaps
```

## Complexity

| Approach | Time Complexity | Space Complexity |
| --- | --- | --- |
| Brute Force | O(k × n + n²) | O(n) |
| Optimal | O(k × n + n²) | O(n) |

Note: Both approaches use the same next-permutation technique. The adjacent swaps are necessary to calculate the minimum number of swaps.
