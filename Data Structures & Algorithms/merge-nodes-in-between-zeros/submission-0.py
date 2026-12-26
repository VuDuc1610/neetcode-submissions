# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        res = ListNode(0)
        ans = res

        tmp = 0
        while head:
            if head.val == 0 and tmp != 0:
                res.next = ListNode(tmp)
                res = res.next
                tmp = 0
            elif head.val != 0:
                tmp += head.val
            head = head.next
        return ans.next
            
            