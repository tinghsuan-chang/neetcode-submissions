class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int): # Time: O(1)
        self.dic = {} # stores key:node
        self.head = Node(-1, -1) # dummy head in linked list
        self.tail = Node(-1, -1) # dummy tail in linked list
        self.head.next = self.tail
        self.tail.prev = self.head
        self.cap = capacity

    # remove node from linked list
    def remove(self, node): # Time: O(1)
        node.prev.next = node.next
        node.next.prev = node.prev
        
    # insert node at end of linked list (before dummy tail)
    def insert_at_end(self, node): # Time: O(1)
        node.next = self.tail
        node.prev = self.tail.prev
        self.tail.prev.next = node
        self.tail.prev = node

    def get(self, key: int) -> int: # Time: O(1)
        if key in self.dic:
            self.remove(self.dic[key])
            self.insert_at_end(self.dic[key])
            return self.dic[key].value
        else:
            return -1

    def put(self, key: int, value: int) -> None: # Time: O(1)
        if key in self.dic:
            self.remove(self.dic[key])
        self.dic[key] = Node(key, value)
        self.insert_at_end(self.dic[key])
        # check capacity
        if len(self.dic) > self.cap:
            del self.dic[self.head.next.key]
            self.remove(self.head.next)

