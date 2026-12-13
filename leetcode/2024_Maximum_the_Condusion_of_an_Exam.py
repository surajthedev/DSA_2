# A teacher is writing a test with n true/false questions, with 'T' denoting true and 'F' denoting false. He wants to confuse the students by maximizing the number of consecutive questions with the same answer (multiple trues or multiple falses in a row).

# You are given a string answerKey, where answerKey[i] is the original answer to the ith question. In addition, you are given an integer k, the maximum number of times you may perform the following operation:

# Change the answer key for any question to 'T' or 'F' (i.e., set answerKey[i] to 'T' or 'F').
# Return the maximum number of consecutive 'T's or 'F's in the answer key after performing the operation at most k times.



# Example 1:

# Input: answerKey = "TTFF", k = 2
# Output: 4
# Explanation: We can replace both the 'F's with 'T's to make answerKey = "TTTT".
# There are four consecutive 'T's.
# Example 2:

# Input: answerKey = "TFFT", k = 1
# Output: 3
# Explanation: We can replace the first 'T' with an 'F' to make answerKey = "FFFT".
# Alternatively, we can replace the second 'T' with an 'F' to make answerKey = "TFFF".
# In both cases, there are three consecutive 'F's.
# Example 3:

# Input: answerKey = "TTFTTFTT", k = 1
# Output: 5
# Explanation: We can replace the first 'F' to make answerKey = "TTTTTFTT"
# Alternatively, we can replace the second 'F' to make answerKey = "TTFTTTTT".
# In both cases, there are five consecutive 'T's.


# Constraints:

# n == answerKey.length
# 1 <= n <= 5 * 104
# answerKey[i] is either 'T' or 'F'
# 1 <= k <= n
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
# 1. Brute Force Approach

python

class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        n = len(answerKey)
        ans = 0

        for i in range(n):
            t = 0
            f = 0

            for j in range(i, n):
                if answerKey[j] == 'T':
                    t += 1
                else:
                    f += 1

                if min(t, f) <= k:
                    ans = max(ans, j - i + 1)
                else:
                    break

        return ans

Time Complexity: O(n²) Space Complexity: O(1)

2. Optimal Approach (Sliding Window)

python

class Solution:
    def maxConsecutiveAnswers(self, answerKey: str, k: int) -> int:
        left = 0
        t = 0
        f = 0
        ans = 0

        for right in range(len(answerKey)):
            if answerKey[right] == 'T':
                t += 1
            else:
                f += 1

            while min(t, f) > k:
                if answerKey[left] == 'T':
                    t -= 1
                else:
                    f -= 1

                left += 1

            ans = max(ans, right - left + 1)

        return ans

Time Complexity: O(n) Space Complexity: O(1)
