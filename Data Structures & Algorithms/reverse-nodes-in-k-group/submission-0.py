class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prevTail = dummy
        curr = head

        while curr:
            groupHead, groupTail, nextGroup = self.reverseList(curr, k)
            
            prevTail.next = groupHead
            
            if not groupTail:
                break

            prevTail = groupTail
            curr = nextGroup

        return dummy.next

    def reverseList(self, node, k):
        check = node
        for _ in range(k):
            if not check:
                return node, None, None  
            check = check.next

        anchor = node  
        back = None
        for _ in range(k):
            front = node.next
            node.next = back
            back = node
            node = front

        return back, anchor, front
