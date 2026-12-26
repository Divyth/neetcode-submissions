# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.ans = float('-inf')

        def dfs(node):
            if not node:
                return 0

            leftSum = max(0, dfs(node.left))
            rightSum = max(0, dfs(node.right))

            self.ans = max(self.ans, node.val + leftSum + rightSum)

            return node.val + max(leftSum, rightSum) # because we take only one branch to maintain U shap ie no more than one fork

        dfs(root)
        return self.ans