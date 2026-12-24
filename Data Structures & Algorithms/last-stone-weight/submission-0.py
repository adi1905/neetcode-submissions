class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        n = len(stones)
        if n == 1:
            return stones[0]
        
        max_heap = []
        for stone in stones:
            heapq.heappush(max_heap, -stone)
        
        while max_heap:
            value1 = -heapq.heappop(max_heap)
            if max_heap:
                value2 = -heapq.heappop(max_heap)

                if value1 == value2:
                    continue
                elif value1 > value2:
                    heapq.heappush(max_heap, -(value1 - value2))
                else:
                    heapq.heappush(max_heap, -(value2 - value1))
            else:
                return value1
        return 0