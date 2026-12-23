class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dit = {}
        
        for i , num in enumerate(nums):
            compliment = target - num
            if compliment in dit:
                return [dit[compliment], i]
            dit[num]=i
