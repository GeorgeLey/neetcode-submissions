"""
understand:
- make a data structure that tracks the least recently used key
- you can retrieve from it any key and if the key does not exist return -1
- you can put something in it at any time if the key exists update the value. if the new pair causes capcity to be exceed remove the lru key
- get and put must be O(1) time

Plan:
- use a linked list to keep track of the used nodes
- have a dictionary that stores a key and then a pointer to the node
    - this allows for instant look up to remove the node from the cache
- make a remove helper to remove from the cache

"""

class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.nxt = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.keys = {}
        self.left = Node(0, 0)
        self.right = Node(0, 0)
        self.left.nxt, self.right.prev = self.right, self.left
    
    def remove(self, node):
        node.prev.nxt, node.nxt.prev = node.nxt, node.prev
    
    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        prev.nxt = nxt.prev = node
        node.nxt, node.prev = nxt, prev

    def get(self, key: int) -> int:
        if key in self.keys:
            self.remove(self.keys[key])
            self.insert(self.keys[key])
            return self.keys[key].val
        return -1    

    def put(self, key: int, value: int) -> None:
        if key in self.keys:
            self.remove(self.keys[key])
        
        self.keys[key] = Node(key, value)
        self.insert(self.keys[key])
        
        if len(self.keys) > self.capacity:
            lru = self.left.nxt
            self.remove(lru)
            del self.keys[lru.key]
        
