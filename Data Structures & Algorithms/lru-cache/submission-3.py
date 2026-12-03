"""
Use a doubly linked list to represent the cache

hashmap where key is the node's key and value is a pointer to the node object in the linked list
"""

class Node:

    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev, self.nxt = None, None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.left, self.right = Node(0,0), Node(0,0)
        self.left.nxt, self.right.prev = self.right, self.left
        self.items = {}

    def remove(self, node):
        prev, nxt = node.prev, node.nxt
        prev.nxt = nxt
        nxt.prev = prev
    
    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        prev.nxt, nxt.prev = node, node
        node.prev, node.nxt = prev, nxt

    def get(self, key: int) -> int:
        if key in self.items:
            node = self.items[key]
            self.remove(node)
            self.insert(node)

            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.items:
            node = self.items[key]
            self.remove(node)
            self.insert(node)
            node.val = value
        else:
            node = Node(key, value)
            self.insert(node)
            self.items[key] = node
        
        if len(self.items) > self.capacity:
            lru = self.left.nxt
            self.remove(lru)
            del self.items[lru.key]
    
