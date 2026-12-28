# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        count = 0
        q = deque([root])
        ans = []

        while q:
            count += 1
            tmp = deque()
            for _ in range(len(q)):
                cur = q.popleft()
                if count % 2 == 0:
                    tmp.appendleft(cur.val)
                else:
                    tmp.append(cur.val)

                if cur.left:
                    q.append(cur.left)
                if cur.right:
                    q.append(cur.right)
            ans.append(list(tmp))

        return ans