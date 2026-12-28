# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if not list1: return list2
        if not list2: return list1

        dummy = ListNode()

        if list1.val < list2.val:
            dummy.next = list1
            list1 = list1.next
        else:
            dummy.next = list2
            list2 = list2.next
        
        curr = dummy.next
        
        while list1 and list2:
            if list1.val<list2.val:
                next_ = list1.next
                curr.next = list1

                curr = curr.next
                list1 = next_
            else:
                next_ = list2.next
                curr.next = list2

                curr = curr.next
                list2 = next_
                
        curr.next = list1 or list2

        return dummy.next