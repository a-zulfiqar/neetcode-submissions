# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # FIND MIDDLE
        slow = head
        fast = head.next

        # slow ends at end of first half
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # REVERSE SECOND HALF
        second = slow.next # start of second half
        slow.next = None # break link at end of first half
        bSecond = None # follow second
        while second:
            tmp = second.next # saves original links
            second.next = bSecond # flip link
            bSecond = second # move bSecond forward
            second = tmp # restore original link

        # MERGE BOTH HALVES
        first = head
        second = bSecond
        while second:
            # keep links
            tmp1 = first.next
            tmp2 = second.next

            first.next = second # set next
            second.next = tmp1 # set next next
            
            # restore links
            first = tmp1
            second = tmp2
