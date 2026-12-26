class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not len(nums):
            return 0
            
        new_set = {num : False for num in nums}
        max_seen = 1
        
        for n in nums:
            if not new_set[n]:
                new_seen = self.checkcon(n, new_set, 1) +  self.checkcon(n, new_set, -1) + 1
                max_seen = max(max_seen, new_seen)

        return max_seen
            

    def checkcon(self, num: int, ns, dr: int) -> int:
        count = 0

        while (num + dr in ns):
            count += 1
            num += dr
            ns[num] = True # num = num + dir
        
        return count


        