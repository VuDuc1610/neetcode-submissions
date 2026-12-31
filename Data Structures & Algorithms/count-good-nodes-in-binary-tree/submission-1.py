# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        ans = 0

        def helper(root, tmp):
            if not root:
                return
            nonlocal ans
            if root.val >= tmp:
                ans += 1
                tmp = max(tmp, root.val)
            helper(root.left, tmp)
            helper(root.right, tmp)
        
        helper(root, float('-inf'))
        return ans