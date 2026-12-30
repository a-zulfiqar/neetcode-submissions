class ListNode:
    def __init__(self, lKey=0, lVal=0) -> None:
        self.lKey, self.lVal = lKey, lVal
        self.lPrev = self.lNext = None

class LRUCache:
    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity

        self.aLeft, self.aRight = ListNode(), ListNode()
        self.aLeft.lNext, self.aRight.lPrev = self.aRight, self.aLeft
        
    def remove(self, key: int) -> None:
        currentNode = self.cache[key]
        
        prevNode = currentNode.lPrev
        prevNode.lNext = currentNode.lNext

        nextNode = currentNode.lNext
        nextNode.lPrev = currentNode.lPrev

        del self.cache[key]

    def insert(self, key: int, value: int) -> None:        
        currentNode = ListNode(key, value)
        self.cache[key] = currentNode  
        
        currentNode.lPrev = self.aLeft
        currentNode.lNext = self.aLeft.lNext
        
        nextNode = self.aLeft.lNext
        nextNode.lPrev = currentNode
        self.aLeft.lNext = currentNode

    def get(self, key: int) -> int:
        if key in self.cache:
            value = self.cache[key].lVal
            self.remove(key)
            self.insert(key, value)
            return value
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(key)
        elif len(self.cache) == self.capacity:
            removeNode = self.aRight.lPrev  
            self.remove(removeNode.lKey)

        self.insert(key, value)     
