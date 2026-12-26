# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def nodesBetweenCriticalPoints(self, head: Optional[ListNode]) -> List[int]:
        prevVal, nxtVal = head.val, float('inf')
        idx = 1
        ans = [float('inf'),-1]
        first = float('inf')
        lastCP = float('inf')

        head = head.next

        while head.next:
            nxtVal = head.next.val
            if (prevVal < head.val and head.val > nxtVal) or (prevVal > head.val and head.val < nxtVal):
                if first == float('inf'):
                    first = idx
                else:
                    ans[1] = idx - first
                    ans[0] = min(ans[0], idx-lastCP)
                lastCP = idx

            prevVal = head.val
            head = head.next
            idx += 1    
        
        if ans[0] == float('inf'):
            ans[0] = -1
        return ans    
            
        
