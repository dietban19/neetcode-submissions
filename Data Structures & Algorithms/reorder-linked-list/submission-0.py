# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        fast = head
        mid = head

        while fast and fast.next:
            fast = fast.next.next
            mid = mid.next

        prev = None
        current = mid.next
        mid.next = None
        while current is not None:
            next_node = current.next
            current.next = prev
            prev=current
            current = next_node



        first = head
        second = prev 

        tmp1 = first
        tmp2 = second




        while second is not None:
            tmp1 = first.next
            tmp2 = second.next
            first.next = second
            second.next = tmp1
            first = tmp1
            second = tmp2


