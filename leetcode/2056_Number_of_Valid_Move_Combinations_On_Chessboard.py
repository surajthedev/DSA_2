# There is an 8 x 8 chessboard containing n pieces (rooks, queens, or bishops). You are given a string array pieces of length n, where pieces[i] describes the type (rook, queen, or bishop) of the ith piece. In addition, you are given a 2D integer array positions also of length n, where positions[i] = [ri, ci] indicates that the ith piece is currently at the 1-based coordinate (ri, ci) on the chessboard.

# When making a move for a piece, you choose a destination square that the piece will travel toward and stop on.

# A rook can only travel horizontally or vertically from (r, c) to the direction of (r+1, c), (r-1, c), (r, c+1), or (r, c-1).
# A queen can only travel horizontally, vertically, or diagonally from (r, c) to the direction of (r+1, c), (r-1, c), (r, c+1), (r, c-1), (r+1, c+1), (r+1, c-1), (r-1, c+1), (r-1, c-1).
# A bishop can only travel diagonally from (r, c) to the direction of (r+1, c+1), (r+1, c-1), (r-1, c+1), (r-1, c-1).
# You must make a move for every piece on the board simultaneously. A move combination consists of all the moves performed on all the given pieces. Every second, each piece will instantaneously travel one square towards their destination if they are not already at it. All pieces start traveling at the 0th second. A move combination is invalid if, at a given time, two or more pieces occupy the same square.

# Return the number of valid move combinations​​​​​.

# Notes:

# No two pieces will start in the same square.
# You may choose the square a piece is already on as its destination.
# If two pieces are directly adjacent to each other, it is valid for them to move past each other and swap positions in one second.


# Example 1:


# Input: pieces = ["rook"], positions = [[1,1]]
# Output: 15
# Explanation: The image above shows the possible squares the piece can move to.
# Example 2:


# Input: pieces = ["queen"], positions = [[1,1]]
# Output: 22
# Explanation: The image above shows the possible squares the piece can move to.
# Example 3:


# Input: pieces = ["bishop"], positions = [[4,3]]
# Output: 12
# Explanation: The image above shows the possible squares the piece can move to.


# Constraints:

# n == pieces.length
# n == positions.length
# 1 <= n <= 4
# pieces only contains the strings "rook", "queen", and "bishop".
# There will be at most one queen on the chessboard.
# 1 <= ri, ci <= 8
# Each positions[i] is distinct.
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
# 1. Brute Force Solution

python


class Solution:
    def countCombinations(self, pieces, positions):
        directions = {
            "rook": [(0, 1), (0, -1), (1, 0), (-1, 0)],
            "bishop": [(1, 1), (1, -1), (-1, 1), (-1, -1)],
            "queen": [
                (0, 1), (0, -1), (1, 0), (-1, 0),
                (1, 1), (1, -1), (-1, 1), (-1, -1)
            ]
        }

        n = len(pieces)
        options = []

        for i in range(n):
            r, c = positions[i]
            moves = [(r, c)]

            for dr, dc in directions[pieces[i]]:
                nr, nc = r + dr, c + dc

                while 1 <= nr <= 8 and 1 <= nc <= 8:
                    moves.append((nr, nc))
                    nr += dr
                    nc += dc

            options.append(moves)

        def is_valid(chosen):
            max_time = max(
                max(abs(chosen[i][0] - positions[i][0]),
                    abs(chosen[i][1] - positions[i][1]))
                for i in range(n)
            )

            for t in range(1, max_time + 1):
                occupied = set()

                for i in range(n):
                    sr, sc = positions[i]
                    er, ec = chosen[i]

                    dist = max(abs(er - sr), abs(ec - sc))

                    if t >= dist:
                        pos = (er, ec)
                    else:
                        dr = (er > sr) - (er < sr)
                        dc = (ec > sc) - (ec < sc)
                        pos = (sr + dr * t, sc + dc * t)

                    if pos in occupied:
                        return False

                    occupied.add(pos)

            return True

        ans = 0
        chosen = []

        def backtrack(idx):
            nonlocal ans

            if idx == n:
                if is_valid(chosen):
                    ans += 1
                return

            for destination in options[idx]:
                chosen.append(destination)
                backtrack(idx + 1)
                chosen.pop()

        backtrack(0)
        return ans


2. Optimal Solution (Backtracking + Pruning)

python


class Solution:
    def countCombinations(self, pieces, positions):
        directions = {
            "rook": [(0, 1), (0, -1), (1, 0), (-1, 0)],
            "bishop": [(1, 1), (1, -1), (-1, 1), (-1, -1)],
            "queen": [
                (0, 1), (0, -1), (1, 0), (-1, 0),
                (1, 1), (1, -1), (-1, 1), (-1, -1)
            ]
        }

        n = len(pieces)
        moves = []

        for i in range(n):
            r, c = positions[i]
            choices = [(0, 0, 0)]

            for dr, dc in directions[pieces[i]]:
                nr, nc = r + dr, c + dc
                steps = 1

                while 1 <= nr <= 8 and 1 <= nc <= 8:
                    choices.append((dr, dc, steps))
                    nr += dr
                    nc += dc
                    steps += 1

            moves.append(choices)

        ans = 0
        chosen = []

        def valid():
            max_time = max(move[2] for move in chosen)

            for t in range(1, max_time + 1):
                occupied = set()

                for i in range(n):
                    sr, sc = positions[i]
                    dr, dc, steps = chosen[i]

                    if t >= steps:
                        pos = (sr + dr * steps, sc + dc * steps)
                    else:
                        pos = (sr + dr * t, sc + dc * t)

                    if pos in occupied:
                        return False

                    occupied.add(pos)

            return True

        def backtrack(idx):
            nonlocal ans

            if idx == n:
                ans += 1
                return

            for move in moves[idx]:
                chosen.append(move)

                if valid():
                    backtrack(idx + 1)

                chosen.pop()

        backtrack(0)
        return ans
