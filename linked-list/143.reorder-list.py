from typing import Optional

#
# @lc app=leetcode id=143 lang=python3
#
# [143] Reorder List
#


# @lc code=start
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        fast, slow = head, head
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next

        mid = slow

        # Now we have a pointer to the end of the list and the middle
        # Reverse the last half
        prev, cur = None, mid
        while cur:
            cur.next, prev, cur = prev, cur, cur.next
        head_of_second_rev = prev

        # ------------------------------------------
        # Update link between first half and reversed second half
        first, second = head, head_of_second_rev
        while second.next:

            next_hop = first.next
            first.next = second
            first = next_hop

            next_hop = second.next
            second.next = first
            second = next_hop


# @lc code=end
