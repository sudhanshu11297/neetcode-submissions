# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True
        left = self.isBalanced(root.left)
        right = self.isBalanced(root.right)
        if right - left == 1 or left - right == 1:
            return True
        else:
            return False