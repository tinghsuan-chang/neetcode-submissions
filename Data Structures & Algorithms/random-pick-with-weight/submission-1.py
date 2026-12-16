import random
#from bisect import bisect_left

class Solution:

    def __init__(self, w: List[int]): # Time: O(n), Space: O(n)
        self.bounds = [] # if w = [2, 5, 3], then bounds = [2, 7, 10]
        cumsum = 0
        for num in w:
            cumsum += num
            self.bounds.append(cumsum)

    def pickIndex(self) -> int: # Time: O(logn) 
        target = random.randint(1, self.bounds[-1])
        l, r = 0, len(self.bounds) - 1
        while l < r:
            m = (l + r) // 2
            if target <= self.bounds[m]:
                r = m 
            else:
                l = m + 1
        return l

        #return bisect_left(self.bounds, target) # performs binary search
        


# Your Solution object will be instantiated and called as such:
# obj = Solution(w)
# param_1 = obj.pickIndex()