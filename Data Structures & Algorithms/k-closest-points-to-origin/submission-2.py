from collections import defaultdict

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []
        dist_points = defaultdict(list)

        for p in points: # Time: O(n)
            d = math.sqrt(p[0]**2 + p[1]**2)
            if d not in dist_points:
                min_heap.append(d) 
            dist_points[d].append(p)
        heapq.heapify(min_heap) # Time: O(n)

        res = []
        while len(res) < k: 
            d = heapq.heappop(min_heap)
            for p in dist_points[d]:
                res.append(p)
        
        return res
            




