# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def partition(self, head: Optional[ListNode], x: int) -> Optional[ListNode]:
        smol, big = ListNode(0), ListNode(0)
        curSmol, curBig = smol, big
        while head:
            if head.val < x:
                smol.next = ListNode(head.val)
                smol = smol.next
            else:
                big.next = ListNode(head.val)
                big = big.next
            head = head.next

        smol.next = curBig.next
        return curSmol.next
            
        
