# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        if not head:
            return None
        slow, fast = head, head
        dummy = ListNode(0,head)
        prev = dummy
        while fast.next and fast.next.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next      
        prev.next = None

        ans = TreeNode(slow.val)
        ans.left = self.sortedListToBST(dummy.next)
        ans.right = self.sortedListToBST(slow.next)

        return ans