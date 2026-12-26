class Solution:
    from collections import defaultdict
    def subarraySum(self, nums: List[int], k: int) -> int:
        dc = defaultdict(int)
        dc[0] = 1
        total = 0
        count = 0

        for i in range(len(nums)):
            total += nums[i]

            if (total - k) in dc:
                count += dc[total - k]

            dc[total] += 1
        
        return count
