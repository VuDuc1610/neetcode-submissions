# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def leafSimilar(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def getLeaf(root, arr):
            if not root:
                return
            if not root.left and not root.right:
                arr.append(root.val)
            getLeaf(root.left, arr)
            getLeaf(root.right, arr)
            return arr
        
        arr1, arr2 = [], []
        getLeaf(root1, arr1)
        getLeaf(root2, arr2)

        return arr1 == arr2