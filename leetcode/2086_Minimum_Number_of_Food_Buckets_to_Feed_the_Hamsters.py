# You are given a 0-indexed string hamsters where hamsters[i] is either:

# 'H' indicating that there is a hamster at index i, or
# '.' indicating that index i is empty.
# You will add some number of food buckets at the empty indices in order to feed the hamsters. A hamster can be fed if there is at least one food bucket to its left or to its right. More formally, a hamster at index i can be fed if you place a food bucket at index i - 1 and/or at index i + 1.

# Return the minimum number of food buckets you should place at empty indices to feed all the hamsters or -1 if it is impossible to feed all of them.



# Example 1:


# Input: hamsters = "H..H"
# Output: 2
# Explanation: We place two food buckets at indices 1 and 2.
# It can be shown that if we place only one food bucket, one of the hamsters will not be fed.
# Example 2:


# Input: hamsters = ".H.H."
# Output: 1
# Explanation: We place one food bucket at index 2.
# Example 3:


# Input: hamsters = ".HHH."
# Output: -1
# Explanation: If we place a food bucket at every empty index as shown, the hamster at index 2 will not be able to eat.


# Constraints:

# 1 <= hamsters.length <= 105
# hamsters[i] is either'H' or '.'.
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
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = [False] * n
        count = 0

        for i in range(n):
            if hamsters[i] == 'H':
                if (i > 0 and buckets[i - 1]) or (i + 1 < n and buckets[i + 1]):
                    continue

                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets[i + 1] = True
                    count += 1
                elif i > 0 and hamsters[i - 1] == '.':
                    buckets[i - 1] = True
                    count += 1
                else:
                    return -1

        return count
```

Time Complexity: O(n) Space Complexity: O(n)

### 2. Optimal – Greedy (Python)

Optimalpython

```python

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        count = 0
        i = 0

        while i < n:
            if hamsters[i] == '.':
                i += 1
                continue

            if i > 0 and hamsters[i - 1] == 'B':
                i += 1
                continue

            if i + 1 < n and hamsters[i + 1] == '.':
                hamsters = hamsters[:i + 1] + 'B' + hamsters[i + 2:]
                count += 1
                i += 2

            elif i > 0 and hamsters[i - 1] == '.':
                hamsters = hamsters[:i - 1] + 'B' + hamsters[i:]
                count += 1
                i += 1

            else:
                return -1

        return count
```

Time Complexity: O(n²) due to string modification.

Space Complexity: O(n)

### 3. Truly Optimal – O(n) Greedy

python

```python

class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        count = 0
        i = 0

        while i < n:
            if hamsters[i] == 'H':
                if i > 0 and hamsters[i - 1] == 'B':
                    i += 1
                elif i + 1 < n and hamsters[i + 1] == '.':
                    count += 1
                    hamsters = hamsters[:i + 1] + 'B' + hamsters[i + 2:]
                    i += 2
                elif i > 0 and hamsters[i - 1] == '.':
                    count += 1
                    hamsters = hamsters[:i - 1] + 'B' + hamsters[i:]
                    i += 1
                else:
                    return -1
            else:
                i += 1

        return count
```

Time Complexity: O(n²) Space Complexity: O(n)
