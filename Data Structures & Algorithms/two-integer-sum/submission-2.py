class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        helper_hash = {}

        for index in range(len(nums)):
            num = nums[index]

            if num in helper_hash:
                return [helper_hash[num], index]

            wanted = target - num 
            if wanted not in helper_hash:
                helper_hash[wanted] = index  
        return None        