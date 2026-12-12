# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)      # handles removing the head itself
        fast = slow = dummy
        for _ in range(n + 1):         # gap of n+1 so slow stops before the target
            fast = fast.next
        while fast:
            fast, slow = fast.next, slow.next
        slow.next = slow.next.next     # unlink the n-th from the end
        return dummy.next
        
            