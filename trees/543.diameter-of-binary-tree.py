from typing import Optional

#
# @lc app=leetcode id=543 lang=python3
#
# [543] Diameter of Binary Tree
#


# @lc code=start
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        # Diameter of a tree is the diff betwen max distance in the left node and the right node
        self.res = 0

        def dfs(node):
            if not node:
                return 0

            depth_l = dfs(node.left)
            depth_r = dfs(node.right)

            self.res = max(self.res, depth_l + depth_r)

            return 1 + max(depth_l, depth_r)

        dfs(root)
        return self.res


# @lc code=end
