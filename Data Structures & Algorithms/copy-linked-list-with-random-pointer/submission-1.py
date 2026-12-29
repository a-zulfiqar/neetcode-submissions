"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':        
        if not head:
            return None
        
        nodeHash = {}
        curr = head

        while curr:
            nodeHash[curr] = Node(curr.val, curr.next, curr.random)
            curr = curr.next

        for copy in nodeHash.values():
            if copy.next:
                copy.next = nodeHash[copy.next]

            if copy.random:
                copy.random = nodeHash[copy.random]

        return nodeHash[head]