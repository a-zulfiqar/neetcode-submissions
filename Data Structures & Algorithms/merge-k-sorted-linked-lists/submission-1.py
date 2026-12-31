# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        
        while len(lists) > 1:
            mergedLists = []

            for i in range (0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i + 1] if (i + 1) < len(lists) else None
                mergedLists.append(self.mergeLists(l1, l2))

            lists = mergedLists

        return lists[0]
    
    def mergeLists(self, l1, l2):
        tail1, tail2 = l1, l2

        anchor = ListNode()
        tailR = anchor

        while tail1 and tail2:
            if tail1.val < tail2.val:
                tailR.next = tail1    
                tail1 = tail1.next
            else:
                tailR.next = tail2
                tail2 = tail2.next

            tailR = tailR.next

        if tail1:
            tailR.next = tail1
        else:
            tailR.next = tail2

        return anchor.next