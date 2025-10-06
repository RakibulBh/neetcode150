from typing import Optional

#
# @lc app=leetcode id=104 lang=python3
#
# [104] Maximum Depth of Binary Tree
#


# @lc code=start
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:

        def recursion(depth, root) -> int:
            if not root:
                return depth

            # Calculate right side depth
            depth_r = recursion(depth + 1, root.right)

            # Calculate left side depth
            depth_l = recursion(depth + 1, root.left)

            return max(depth_r, depth_l)

        return recursion(0, root)


# @lc code=end
