# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not (head and head.next):
            return

        slow, fast = head, head
        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        stack = []
        curr = slow.next
        slow.next = None

        while curr:
            stack.append(curr)
            curr = curr.next


        curr = head
        while stack:
            tmp = curr.next

            curr.next = stack.pop()
            curr.next.next = tmp
            curr = tmp
        