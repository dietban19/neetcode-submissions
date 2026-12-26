# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        fast, slow = head, head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        prev = None
        current = slow
        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        first = head
        right = prev
        while right is not None:
            if right.val != first.val:
                return False
            right = right.next
            first = first.next
        
        return True
        

# 0->1->2->2->1->0
# 0 0 
# 1 2
# 2 1
# 2 null
# mid = second 2
# 0->1->2->2<-1<-0

