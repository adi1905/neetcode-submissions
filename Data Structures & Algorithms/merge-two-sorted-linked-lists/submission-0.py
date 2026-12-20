# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode(0)
        list3 = dummy

        while list1 is not None and list2 is not None:
            if list1.val > list2.val:
                list3.next = list2
                list2 = list2.next
            else:
                list3.next = list1
                list1 = list1.next

            list3 = list3.next

        while list1 is not None:
            list3.next = list1
            list1 = list1.next
            list3 = list3.next

        while list2 is not None:
            list3.next = list2
            list2 = list2.next
            list3 = list3.next

        return dummy.next