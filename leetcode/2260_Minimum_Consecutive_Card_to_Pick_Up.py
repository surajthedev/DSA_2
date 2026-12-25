# You are given an integer array cards where cards[i] represents the value of the ith card. A pair of cards are matching if the cards have the same value.

# Return the minimum number of consecutive cards you have to pick up to have a pair of matching cards among the picked cards. If it is impossible to have matching cards, return -1.



# Example 1:

# Input: cards = [3,4,2,3,4,7]
# Output: 4
# Explanation: We can pick up the cards [3,4,2,3] which contain a matching pair of cards with value 3. Note that picking up the cards [4,2,3,4] is also optimal.
# Example 2:

# Input: cards = [1,0,5,3]
# Output: -1
# Explanation: There is no way to pick up a set of consecutive cards that contain a pair of matching cards.


# Constraints:

# 1 <= cards.length <= 105
# 0 <= cards[i] <= 106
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
# Brute Force Solution

python

class Solution:
    def minimumCardPickup(self, cards: List[int]) -> int:
        ans = float('inf')
        n = len(cards)

        for i in range(n):
            seen = set()

            for j in range(i, n):
                if cards[j] in seen:
                    ans = min(ans, j - i + 1)
                    break

                seen.add(cards[j])

        return ans if ans != float('inf') else -1

Optimal Solution

python

class Solution:
    def minimumCardPickup(self, cards: List[int]) -> int:
        last_seen = {}
        ans = float('inf')

        for i, card in enumerate(cards):
            if card in last_seen:
                ans = min(ans, i - last_seen[card] + 1)

            last_seen[card] = i

        return ans if ans != float('inf') else -1
