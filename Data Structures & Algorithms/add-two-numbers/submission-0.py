# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        lSum = 0

        tail1, tail2 = l1, l2

        anchor = ListNode()
        tailA = anchor

        while tail1 or tail2 or lSum != 0:
            if tail1:
                lSum += tail1.val
                tail1 = tail1.next

            if tail2:
                lSum += tail2.val
                tail2 = tail2.next

            if lSum >= 10:
                num = lSum % 10
                tailA.next = ListNode(num)
                lSum = lSum // 10
            else:
                tailA.next = ListNode(lSum)
                lSum = 0
            
            tailA = tailA.next

        return anchor.next