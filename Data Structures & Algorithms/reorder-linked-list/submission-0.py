# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. middle: slow stops at the end of the first half (first half gets the extra node)
        slow, fast = head, head.next
        while fast and fast.next:
            slow, fast = slow.next, fast.next.next
        second, slow.next = slow.next, None      # cut the list in two

        # 2. reverse the second half
        prev = None
        while second:
            second.next, prev, second = prev, second, second.next

        # 3. merge: first, second, first, second, ...
        first, second = head, prev
        while second:                            # second half is never longer than the first
            n1, n2 = first.next, second.next
            first.next, second.next = second, n1
            first, second = n1, n2

        
            



           



        