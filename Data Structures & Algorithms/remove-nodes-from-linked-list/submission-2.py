# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def reverse(node):
            prev = None
            while node:
                tmp = node.next
                node.next = prev
                prev = node
                node = tmp
            return prev
        
        head = reverse(head)
        cur = head

        while cur.next:
            if cur.next.val < cur.val:
                cur.next = cur.next.next
            else:
                cur = cur.next
        return reverse(head)
