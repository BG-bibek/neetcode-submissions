class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pair_id={}
        for i, num in enumerate(nums):
            if num in pair_id:
                return [pair_id[num], i]
            pair_id[target-num] = i
            
