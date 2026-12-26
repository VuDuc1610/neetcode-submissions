# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeInBetween(self, list1: Optional[ListNode], a: int, b: int, list2: Optional[ListNode]) -> Optional[ListNode]:
        head = list1
        l, r = head, head
        copyA = a - 1

        while a > 0:
            l = l.next
            a -= 1
        
        while b > 0:
            r = r.next
            b -= 1
        r = r.next

        while copyA > 0:
            list1 = list1.next
            copyA -= 1
        list1.next = list2

        while list2.next:
            list2 = list2.next
        list2.next = r

        return head
        