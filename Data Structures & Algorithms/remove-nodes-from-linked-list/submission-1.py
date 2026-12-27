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
        
        tmp = reverse(head)
        cur = tmp
        arr = []
        curMax = tmp.val
        while tmp:
            curMax = max(tmp.val, curMax)
            arr.append(curMax)
            tmp = tmp.next
        arr.reverse()
        
        cur = reverse(cur)
        i = 0
        res = ListNode(0)
        ans = res

        while cur:
            if cur.val >= arr[i]:
                res.next = ListNode(cur.val)
                res = res.next
            cur = cur.next
            i += 1

        return ans.next


