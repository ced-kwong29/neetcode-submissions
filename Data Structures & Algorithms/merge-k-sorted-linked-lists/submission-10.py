# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        def merge(list1, list2):
            if not list1:
                return list2

            if not list2:
                return list1

            dummy = ListNode()
            pos = dummy
            while list1 and list2:
                if list1.val < list2.val:
                    pos.next = list1
                    list1 = list1.next
                else:
                    pos.next = list2
                    list2 = list2.next

                pos = pos.next

            pos.next = list2 if not list1 else list1
            return dummy.next

        if not lists:
            return None

        total = len(lists)
        while total > 1:
            currLists = []
            start = total % 2
            if start > 0:
                currLists.append(lists[0])

            for i in range(start + 1, total, 2):
                merged = merge(lists[i - 1], lists[i])
                currLists.append(merged)

            lists = currLists
            total = total // 2 + start

        return lists[0]
