class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 1:
            ns = heapq.heappop_max(stones) - heapq.heappop_max(stones)

            if (ns != 0):
                heapq.heappush_max(stones, ns)
            
        
        if not stones: 
            return 0
        return stones[0]
            
        