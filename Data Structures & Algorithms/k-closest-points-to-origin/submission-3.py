from collections import defaultdict
import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []

        for x, y in points: # Time: O(n)
            d = x**2 + y**2
            min_heap.append([d, x, y])

        heapq.heapify(min_heap) # Time: O(n)

        res = []
        while len(res) < k: # Time: O(klogn)
            d, x, y = heapq.heappop(min_heap)
            res.append([x, y])
        
        return res
            
# Time: O(n + klogn)
# Space: O(n)



