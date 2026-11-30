class MyHashSet:

    def __init__(self):
        self.stack=[]

    def add(self, key: int) -> None:
        if self.contains(key):
            return
        self.stack.append(key)

    def remove(self, key: int) -> None:
        if self.contains(key):
            self.stack.remove(key)

    def contains(self, key: int) -> bool:
        for i in range(len(self.stack)):
            if self.stack[i]==key:
                return True
        return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)