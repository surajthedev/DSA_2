# You are given a string s (0-indexed)​​​​​​. You are asked to perform the following operation on s​​​​​​ until you get a sorted string:

# Find the largest index i such that 1 <= i < s.length and s[i] < s[i - 1].
# Find the largest index j such that i <= j < s.length and s[k] < s[i - 1] for all the possible values of k in the range [i, j] inclusive.
# Swap the two characters at indices i - 1​​​​ and j​​​​​.
# Reverse the suffix starting at index i​​​​​​.
# Return the number of operations needed to make the string sorted. Since the answer can be too large, return it modulo 109 + 7.



# Example 1:

# Input: s = "cba"
# Output: 5
# Explanation: The simulation goes as follows:
# Operation 1: i=2, j=2. Swap s[1] and s[2] to get s="cab", then reverse the suffix starting at 2. Now, s="cab".
# Operation 2: i=1, j=2. Swap s[0] and s[2] to get s="bac", then reverse the suffix starting at 1. Now, s="bca".
# Operation 3: i=2, j=2. Swap s[1] and s[2] to get s="bac", then reverse the suffix starting at 2. Now, s="bac".
# Operation 4: i=1, j=1. Swap s[0] and s[1] to get s="abc", then reverse the suffix starting at 1. Now, s="acb".
# Operation 5: i=2, j=2. Swap s[1] and s[2] to get s="abc", then reverse the suffix starting at 2. Now, s="abc".
# Example 2:

# Input: s = "aabaa"
# Output: 2
# Explanation: The simulation goes as follows:
# Operation 1: i=3, j=4. Swap s[2] and s[4] to get s="aaaab", then reverse the substring starting at 3. Now, s="aaaba".
# Operation 2: i=4, j=4. Swap s[3] and s[4] to get s="aaaab", then reverse the substring starting at 4. Now, s="aaaab".


# Constraints:

# 1 <= s.length <= 3000
# s​​​​​​ consists only of lowercase English letters.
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
# ### 1. Brute Force Approach (Simulation)

python

```python

class Solution:
    def makeStringSorted(self, s: str) -> int:
        MOD = 10**9 + 7
        s = list(s)
        ans = 0

        while True:
            i = len(s) - 1

            while i > 0 and s[i] >= s[i - 1]:
                i -= 1

            if i == 0:
                break

            j = len(s) - 1

            while s[j] >= s[i - 1]:
                j -= 1

            s[i - 1], s[j] = s[j], s[i - 1]
            s[i:] = reversed(s[i:])

            ans += 1

        return ans % MOD
```

### 2. Optimal Approach (Combinatorics + Fenwick Tree)

Optimalpython


class Solution:
    def makeStringSorted(self, s: str) -> int:
        MOD = 10**9 + 7
        n = len(s)

        fact = [1] * (n + 1)
        inv_fact = [1] * (n + 1)

        for i in range(1, n + 1):
            fact[i] = fact[i - 1] * i % MOD

        inv_fact[n] = pow(fact[n], MOD - 2, MOD)

        for i in range(n - 1, -1, -1):
            inv_fact[i] = inv_fact[i + 1] * (i + 1) % MOD

        count = [0] * 26

        for ch in s:
            count[ord(ch) - 97] += 1

        bit = [0] * 27

        def update(idx, val):
            while idx <= 26:
                bit[idx] += val
                idx += idx & -idx

        def query(idx):
            res = 0
            while idx > 0:
                res += bit[idx]
                idx -= idx & -idx
            return res

        for i in range(26):
            update(i + 1, count[i])

        ans = 0

        for i, ch in enumerate(s):
            x = ord(ch) - 97

            smaller = query(x)

            ways = fact[n - i - 1]

            for c in count:
                ways = ways * inv_fact[c] % MOD

            ans = (ans + smaller * ways) % MOD

            count[x] -= 1
            update(x + 1, -1)

        return ans
