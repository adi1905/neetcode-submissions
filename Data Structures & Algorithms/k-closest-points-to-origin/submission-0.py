class Item:
    def __init__(self, distance, index):
        self.distance = distance
        self.index = index

    def __lt__(self, other):
        return self.distance > other.distance

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []
        for i, point in enumerate(points):
            distance = math.sqrt(point[0] ** 2 + point[1]**2)
            heapq.heappush(max_heap, Item(distance, i))
            
            if len(max_heap) > k:
                heapq.heappop(max_heap)

        ans = []
        for i in range(k):
            item = heapq.heappop(max_heap)
            ans.append(points[item.index])
        return ans