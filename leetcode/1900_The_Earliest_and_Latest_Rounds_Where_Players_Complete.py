# There is a tournament where n players are participating. The players are standing in a single row and are numbered from 1 to n based on their initial standing position (player 1 is the first player in the row, player 2 is the second player in the row, etc.).

# The tournament consists of multiple rounds (starting from round number 1). In each round, the ith player from the front of the row competes against the ith player from the end of the row, and the winner advances to the next round. When the number of players is odd for the current round, the player in the middle automatically advances to the next round.

# For example, if the row consists of players 1, 2, 4, 6, 7
# Player 1 competes against player 7.
# Player 2 competes against player 6.
# Player 4 automatically advances to the next round.
# After each round is over, the winners are lined back up in the row based on the original ordering assigned to them initially (ascending order).

# The players numbered firstPlayer and secondPlayer are the best in the tournament. They can win against any other player before they compete against each other. If any two other players compete against each other, either of them might win, and thus you may choose the outcome of this round.

# Given the integers n, firstPlayer, and secondPlayer, return an integer array containing two values, the earliest possible round number and the latest possible round number in which these two players will compete against each other, respectively.



# Example 1:

# Input: n = 11, firstPlayer = 2, secondPlayer = 4
# Output: [3,4]
# Explanation:
# One possible scenario which leads to the earliest round number:
# First round: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
# Second round: 2, 3, 4, 5, 6, 11
# Third round: 2, 3, 4
# One possible scenario which leads to the latest round number:
# First round: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
# Second round: 1, 2, 3, 4, 5, 6
# Third round: 1, 2, 4
# Fourth round: 2, 4
# Example 2:

# Input: n = 5, firstPlayer = 1, secondPlayer = 5
# Output: [1,1]
# Explanation: The players numbered 1 and 5 compete in the first round.
# There is no way to make them compete in any other round.


# Constraints:

# 2 <= n <= 28
# 1 <= firstPlayer < secondPlayer <= n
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
    def earliestAndLatest(self, n, firstPlayer, secondPlayer):
        from functools import lru_cache

        @lru_cache(None)
        def dfs(players):
            m = len(players)

            for i in range(m // 2):
                a = players[i]
                b = players[m - 1 - i]

                if (a == firstPlayer and b == secondPlayer) or \
                   (a == secondPlayer and b == firstPlayer):
                    return (1, 1)

            next_players = set()

            def generate(i, winners):
                if i >= m // 2:
                    if m % 2:
                        winners.append(players[m // 2])

                    next_players.add(tuple(winners))
                    return

                a = players[i]
                b = players[m - 1 - i]

                if a in (firstPlayer, secondPlayer):
                    generate(i + 1, winners + [a])
                elif b in (firstPlayer, secondPlayer):
                    generate(i + 1, winners + [b])
                else:
                    generate(i + 1, winners + [a])
                    generate(i + 1, winners + [b])

            generate(0, [])

            earliest = float('inf')
            latest = 0

            for nxt in next_players:
                e, l = dfs(nxt)
                earliest = min(earliest, e + 1)
                latest = max(latest, l + 1)

            return earliest, latest

        return list(dfs(tuple(range(1, n + 1))))
```

### 2. Optimal Approach (Dynamic Programming + Memoization)

python

```python

class Solution:
    def earliestAndLatest(self, n, firstPlayer, secondPlayer):
        from functools import lru_cache

        @lru_cache(None)
        def dp(n, a, b):
            if a + b == n + 1:
                return 1, 1

            if a + b > n + 1:
                a, b = n + 1 - b, n + 1 - a

            earliest = float('inf')
            latest = 0

            mid = (n + 1) // 2

            for i in range(1, a + 1):
                for j in range(a + 1, b + 1):
                    left = i - 1
                    between = j - i - 1
                    right = n - j - (b - j)

                    if left > mid or between > mid:
                        continue

                    if left + between + right != mid - 2:
                        continue

                    next_a = i
                    next_b = i + between + 1

                    e, l = dp(mid, next_a, next_b)

                    earliest = min(earliest, e + 1)
                    latest = max(latest, l + 1)

            return earliest, latest

        return list(dp(n, firstPlayer, secondPlayer))
```
