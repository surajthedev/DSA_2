# You are given the head of a linked list.

# The nodes in the linked list are sequentially assigned to non-empty groups whose lengths form the sequence of the natural numbers (1, 2, 3, 4, ...). The length of a group is the number of nodes assigned to it. In other words,

# The 1st node is assigned to the first group.
# The 2nd and the 3rd nodes are assigned to the second group.
# The 4th, 5th, and 6th nodes are assigned to the third group, and so on.
# Note that the length of the last group may be less than or equal to 1 + the length of the second to last group.

# Reverse the nodes in each group with an even length, and return the head of the modified linked list.



# Example 1:


# Input: head = [5,2,6,3,9,1,7,3,8,4]
# Output: [5,6,2,3,9,1,4,8,3,7]
# Explanation:
# - The length of the first group is 1, which is odd, hence no reversal occurs.
# - The length of the second group is 2, which is even, hence the nodes are reversed.
# - The length of the third group is 3, which is odd, hence no reversal occurs.
# - The length of the last group is 4, which is even, hence the nodes are reversed.
# Example 2:


# Input: head = [1,1,0,6]
# Output: [1,0,1,6]
# Explanation:
# - The length of the first group is 1. No reversal occurs.
# - The length of the second group is 2. The nodes are reversed.
# - The length of the last group is 1. No reversal occurs.
# Example 3:


# Input: head = [1,1,0,6,5]
# Output: [1,0,1,5,6]
# Explanation:
# - The length of the first group is 1. No reversal occurs.
# - The length of the second group is 2. The nodes are reversed.
# - The length of the last group is 2. The nodes are reversed.


# Constraints:

# The number of nodes in the list is in the range [1, 105].
# 0 <= Node.val <= 105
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
#
#
# 1. Brute Force (Array + Linked List)

python

class Solution:
    def reverseEvenLengthGroups(self, head):
        arr = []
        curr = head

        while curr:
            arr.append(curr.val)
            curr = curr.next

        idx = 0
        group = 1

        while idx < len(arr):
            length = min(group, len(arr) - idx)

            if length % 2 == 0:
                arr[idx:idx + length] = arr[idx:idx + length][::-1]

            idx += length
            group += 1

        curr = head
        idx = 0

        while curr:
            curr.val = arr[idx]
            idx += 1
            curr = curr.next

        return head

Time Complexity: O(n) Space Complexity: O(n)

2. Optimal Solution (In-place Linked List Reversal)

python

class Solution:
    def reverseEvenLengthGroups(self, head):
        dummy = ListNode(0)
        dummy.next = head

        prev = dummy
        curr = head
        group = 1

        while curr:
            count = 0
            temp = curr

            while count < group and temp:
                temp = temp.next
                count += 1

            if count % 2 == 0:
                tail = curr
                prev_node = temp
                node = curr

                for _ in range(count):
                    nxt = node.next
                    node.next = prev_node
                    prev_node = node
                    node = nxt

                prev.next = prev_node
                prev = tail
                curr = temp

            else:
                for _ in range(count):
                    prev = curr
                    curr = curr.next

            group += 1

        return dummy.next

Time Complexity: O(n)

Space Complexity: O(1)
