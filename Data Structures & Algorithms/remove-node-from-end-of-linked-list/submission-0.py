# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        left = head
        right = head

        # Move right n steps ahead
        for _ in range(n):
            right = right.next

        # If right is None, we need to remove the head
        if right is None:
            return head.next

        # Move both pointers until right reaches the last node
        while right.next:
            left = left.next
            right = right.next

        # Skip the node we want to remove
        left.next = left.next.next

        return head