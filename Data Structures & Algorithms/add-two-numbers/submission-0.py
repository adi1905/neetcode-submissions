# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        list3 = dummy

        carry = 0
        
        while l1 is not None or l2 is not None or carry!=0:
            currSum = 0
            if l1 is not None:
                currSum +=l1.val
                l1 = l1.next
            if l2 is not None:
                currSum+=l2.val
                l2 = l2.next
            if carry!=0:
                currSum+=carry
            
            list3.next = ListNode(currSum%10)
            carry = currSum // 10
            list3 = list3.next
        
        return dummy.next

        