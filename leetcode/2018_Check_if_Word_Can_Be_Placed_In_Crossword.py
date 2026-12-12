# You are given an m x n matrix board, representing the current state of a crossword puzzle. The crossword contains lowercase English letters (from solved words), ' ' to represent any empty cells, and '#' to represent any blocked cells.

# A word can be placed horizontally (left to right or right to left) or vertically (top to bottom or bottom to top) in the board if:

# It does not occupy a cell containing the character '#'.
# The cell each letter is placed in must either be ' ' (empty) or match the letter already on the board.
# There must not be any empty cells ' ' or other lowercase letters directly left or right of the word if the word was placed horizontally.
# There must not be any empty cells ' ' or other lowercase letters directly above or below the word if the word was placed vertically.
# Given a string word, return true if word can be placed in board, or false otherwise.



# Example 1:


# Input: board = [["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]], word = "abc"
# Output: true
# Explanation: The word "abc" can be placed as shown above (top to bottom).
# Example 2:


# Input: board = [[" ", "#", "a"], [" ", "#", "c"], [" ", "#", "a"]], word = "ac"
# Output: false
# Explanation: It is impossible to place the word because there will always be a space/letter above or below it.
# Example 3:


# Input: board = [["#", " ", "#"], [" ", " ", "#"], ["#", " ", "c"]], word = "ca"
# Output: true
# Explanation: The word "ca" can be placed as shown above (right to left).


# Constraints:

# m == board.length
# n == board[i].length
# 1 <= m * n <= 2 * 105
# board[i][j] will be ' ', '#', or a lowercase English letter.
# 1 <= word.length <= max(m, n)
# word will contain only lowercase English letters.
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
# 1. Brute Force Approach — O(m × n × L)

python

class Solution:
    def placeWordInCrossword(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        L = len(word)

        def check(cells, w):
            if len(cells) != L:
                return False

            for i in range(L):
                r, c = cells[i]

                if board[r][c] != ' ' and board[r][c] != w[i]:
                    return False

            return True

        for r in range(m):
            for c in range(n):
                if c == 0 or board[r][c - 1] == '#':
                    cells = []
                    j = c

                    while j < n and board[r][j] != '#':
                        cells.append((r, j))
                        j += 1

                    if check(cells, word) or check(cells, word[::-1]):
                        return True

                if r == 0 or board[r - 1][c] == '#':
                    cells = []
                    i = r

                    while i < m and board[i][c] != '#':
                        cells.append((i, c))
                        i += 1

                    if check(cells, word) or check(cells, word[::-1]):
                        return True

        return False

2. Optimal Approach — O(m × n × L)

python

class Solution:
    def placeWordInCrossword(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])
        L = len(word)

        def check(r, c, dr, dc):
            if 0 <= r - dr < m and 0 <= c - dc < n:
                if board[r - dr][c - dc] != '#':
                    return False

            for i in range(L):
                nr = r + i * dr
                nc = c + i * dc

                if not (0 <= nr < m and 0 <= nc < n):
                    return False

                if board[nr][nc] != ' ' and board[nr][nc] != word[i]:
                    return False

            nr = r + L * dr
            nc = c + L * dc

            if 0 <= nr < m and 0 <= nc < n:
                if board[nr][nc] != '#':
                    return False

            return True

        for r in range(m):
            for c in range(n):
                if board[r][c] == '#':
                    continue

                for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    if check(r, c, dr, dc):
                        return True

        return False
