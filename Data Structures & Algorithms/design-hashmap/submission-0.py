class ListNode:
    def __init__(self, key = -1, value = -1, next = None):
        self.key = key
        self.value = value
        self.next = next

class MyHashMap:

    def __init__(self):
        self.keys = []
        self.size = 4092
        self.values = [ListNode() for i in range(self.size)]

    def hash(self, key) -> int:
        return key % self.size

    def put(self, key: int, value: int) -> None:
        hashed = self.hash(key)
        if key in self.keys:
            cur = self.values[hashed]
            prev = None
            while cur.key != key:
                prev, cur = cur, cur.next
            cur.value = value
            return

        self.keys.append(key)

        cur = self.values[hashed]
        prev = None
        while cur != None:
            prev, cur = cur, cur.next
        prev.next = ListNode(key, value, None)
        
    def get(self, key: int) -> int:
        hashed = self.hash(key)
        if key not in self.keys:
            return -1
        cur = self.values[hashed]
        prev = None
        while cur.key != key:
            prev, cur = cur, cur.next
        return cur.value


    def remove(self, key: int) -> None:
        if key in self.keys:
            self.keys.remove(key)

            hashed = self.hash(key)
            cur = self.values[hashed]
            prev = None
            while cur.key != key:
                prev, cur = cur, cur.next
            prev.next = cur.next
            del cur

# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)