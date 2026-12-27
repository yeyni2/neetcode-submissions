class Solution:
    def canJump(self, nums: List[int]) -> bool:
        last = 1

        for i, num in enumerate(nums):
            if i >= last:
                return False 
            
            last = max(i + num + 1, last)
            
            if last >= len(nums):
                return True

        return False
        


        