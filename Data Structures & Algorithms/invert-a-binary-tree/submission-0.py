# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None

        root.left, root.right = root.right, root.left

        # 3. Recurse: make both children do the same
        self.invertTree(root.left)
        self.invertTree(root.right)

        # 4. Return what the problem wants
        return root

        