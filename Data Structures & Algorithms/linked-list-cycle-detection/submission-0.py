# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        fast, slow = head, head
        while fast and fast.next:
            print(fast.val, slow.val)
            slow = slow.next
            fast = fast.next.next

            if fast == slow:
                return True
        return False
        

        # while curr is not None:
        #     print(curr.val)
        #     curr = curr.next



        