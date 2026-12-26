# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        if head is None:
            return None

        while head and head.val == val:
            temp = head
            head = temp.next
        # # we want current, and current.next
        current = head
        while current and current.next is not None:
            if current.next.val == val:
                current.next = current.next.next
                continue
            current = current.next
        return head



