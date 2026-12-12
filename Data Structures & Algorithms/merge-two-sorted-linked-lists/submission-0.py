# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1, list2):
        
        if not list1:
            return list2
        if not list2:
            return list1
        
        dummy=ListNode(0)

        if list1.val < list2.val:
            dummy.next,list1.next=list1,self.mergeTwoLists(list1.next,list2)
        else:
            dummy.next,list2.next=list2,self.mergeTwoLists(list1,list2.next)

        return dummy.next
            