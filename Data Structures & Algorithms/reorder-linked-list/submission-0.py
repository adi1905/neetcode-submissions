# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def findMiddle(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def reverseList(self, head):
        prev = None
        curr = head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        middle = self.findMiddle(head)
        print(middle.val)
        second = middle.next
        middle.next = None

        revPointer = self.reverseList(second)
        curr = head
        while revPointer:
            nxt = curr.next
            revNext = revPointer.next
            curr.next = revPointer
            revPointer.next = nxt
            curr = nxt
            revPointer = revNext
        

