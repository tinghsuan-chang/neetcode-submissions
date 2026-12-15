import random

class RandomizedSet:

    def __init__(self):
        self.items = []
        self.dic = {}

    def insert(self, val: int) -> bool:
        if val in self.dic:
            return False
        else:
            self.items.append(val)
            self.dic[val] = len(self.items) - 1
            return True

    def remove(self, val: int) -> bool:
        if val in self.dic:
            pos = self.dic[val] # val's current position in list
            if pos != len(self.items) - 1:
                last = self.items[-1] # last item in list
                self.items[pos], self.items[-1] = last, val # swap position with last item
                self.dic[last] = pos
            self.items.pop() # remove val
            del self.dic[val]
            return True
        else:
            return False

    def getRandom(self) -> int:
        return random.choice(self.items)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()