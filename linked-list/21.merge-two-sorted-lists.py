from typing import Optional

#
# @lc app=leetcode id=21 lang=python3
#
# [21] Merge Two Sorted Lists
#


# @lc code=start
# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeTwoLists(
        self, list1: Optional[ListNode], list2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()

        h1, h2 = list1, list2
        curr = dummy

        while h1 and h2:
            if h1.val < h2.val:
                curr.next = h1
                curr = h1
                h1 = h1.next
            else:
                curr.next = h2
                curr = h2
                h2 = h2.next

        if h1:
            curr.next = h1
        elif h2:
            curr.next = h2

        return dummy.next


# @lc code=end
