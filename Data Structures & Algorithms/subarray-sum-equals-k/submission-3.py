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
                print(total - k, " :", dc[total - k])
                count += dc[total - k]

            dc[total] += 1
            
        # print(dc)

        # for i in range(len(nums) - 1, -1 ,-1):
        #     count += dc[total - k]
        #     total -= nums[i]
        
        return count
