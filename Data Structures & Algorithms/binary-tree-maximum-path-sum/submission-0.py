# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = []
        def dfs(root):
            if not root:
                return float('-inf')

            left = dfs(root.left)
            right = dfs(root.right)

            res.append(max(root.val, root.val + left, root.val + right, root.val + left + right))
            return max(root.val, root.val + left, root.val + right)

        dfs(root)

        return max(res)