class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        complements = {}

        for i in range(len(nums)):

            current_complement = target - nums[i]

            if current_complement in complements:
                return [complements[current_complement], i]
            
            else:
                complements[nums[i]] = i
        
        
        