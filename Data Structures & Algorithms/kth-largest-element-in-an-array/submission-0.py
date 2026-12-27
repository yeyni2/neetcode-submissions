class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        a = [-s for s in nums]
        heapq.heapify(a)

        for i in range(k):
            k = -heapq.heappop(a)
        
        return k
        