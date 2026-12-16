from bisect import bisect_left

class Solution:

    def __init__(self, w: List[int]):
        self.bounds = [] # if w = [2, 5, 3], then bounds = [2, 7, 10]
        cumsum = 0
        for num in w:
            cumsum += num
            self.bounds.append(cumsum)

    def pickIndex(self) -> int:
        target = random.randint(1, self.bounds[-1])
        return bisect_left(self.bounds, target)
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()