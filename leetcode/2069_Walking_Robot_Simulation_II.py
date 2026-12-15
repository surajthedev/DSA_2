# A width x height grid is on an XY-plane with the bottom-left cell at (0, 0) and the top-right cell at (width - 1, height - 1). The grid is aligned with the four cardinal directions ("North", "East", "South", and "West"). A robot is initially at cell (0, 0) facing direction "East".

# The robot can be instructed to move for a specific number of steps. For each step, it does the following.

# Attempts to move forward one cell in the direction it is facing.
# If the cell the robot is moving to is out of bounds, the robot instead turns 90 degrees counterclockwise and retries the step.
# After the robot finishes moving the number of steps required, it stops and awaits the next instruction.

# Implement the Robot class:

# Robot(int width, int height) Initializes the width x height grid with the robot at (0, 0) facing "East".
# void step(int num) Instructs the robot to move forward num steps.
# int[] getPos() Returns the current cell the robot is at, as an array of length 2, [x, y].
# String getDir() Returns the current direction of the robot, "North", "East", "South", or "West".


# Example 1:

# example-1
# Input
# ["Robot", "step", "step", "getPos", "getDir", "step", "step", "step", "getPos", "getDir"]
# [[6, 3], [2], [2], [], [], [2], [1], [4], [], []]
# Output
# [null, null, null, [4, 0], "East", null, null, null, [1, 2], "West"]

# Explanation
# Robot robot = new Robot(6, 3); // Initialize the grid and the robot at (0, 0) facing East.
# robot.step(2);  // It moves two steps East to (2, 0), and faces East.
# robot.step(2);  // It moves two steps East to (4, 0), and faces East.
# robot.getPos(); // return [4, 0]
# robot.getDir(); // return "East"
# robot.step(2);  // It moves one step East to (5, 0), and faces East.
#                 // Moving the next step East would be out of bounds, so it turns and faces North.
#                 // Then, it moves one step North to (5, 1), and faces North.
# robot.step(1);  // It moves one step North to (5, 2), and faces North (not West).
# robot.step(4);  // Moving the next step North would be out of bounds, so it turns and faces West.
#                 // Then, it moves four steps West to (1, 2), and faces West.
# robot.getPos(); // return [1, 2]
# robot.getDir(); // return "West"



# Constraints:

# 2 <= width, height <= 100
# 1 <= num <= 105
# At most 104 calls in total will be made to step, getPos, and getDir.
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
# 1. Brute Force (Simulation)

python

class Robot:

    def __init__(self, width: int, height: int):
        self.w = width
        self.h = height
        self.x = 0
        self.y = 0
        self.d = 1
        self.directions = ["East", "North", "West", "South"]
        self.moves = [(1, 0), (0, 1), (-1, 0), (0, -1)]

    def step(self, num: int) -> None:
        for _ in range(num):
            dx, dy = self.moves[self.d]

            nx = self.x + dx
            ny = self.y + dy

            if not (0 <= nx < self.w and 0 <= ny < self.h):
                self.d = (self.d + 1) % 4
                dx, dy = self.moves[self.d]

                nx = self.x + dx
                ny = self.y + dy

            self.x = nx
            self.y = ny

    def getPos(self):
        return [self.x, self.y]

    def getDir(self):
        return self.directions[self.d]

Time Complexity: O(num) per step call.

Space Complexity: O(1)

2. Optimal Solution (Math + Perimeter Simulation)

python

class Robot:

    def __init__(self, width: int, height: int):
        self.w = width
        self.h = height
        self.x = 0
        self.y = 0
        self.d = 0
        self.perimeter = 2 * (width + height) - 4
        self.directions = ["East", "North", "West", "South"]

    def step(self, num: int) -> None:
        num %= self.perimeter

        if num == 0:
            return

        if self.x == 0 and self.y == 0 and self.d == 0:
            self.d = 0

        while num > 0:
            if self.d == 0:
                move = min(num, self.w - 1 - self.x)
                self.x += move
            elif self.d == 1:
                move = min(num, self.h - 1 - self.y)
                self.y += move
            elif self.d == 2:
                move = min(num, self.x)
                self.x -= move
            else:
                move = min(num, self.y)
                self.y -= move

            num -= move

            if num > 0:
                self.d = (self.d + 1) % 4

    def getPos(self):
        return [self.x, self.y]

    def getDir(self):
        return self.directions[self.d]

Time Complexity: O(1) per step call (at most 4 boundary movements).

Space Complexity: O(1)
