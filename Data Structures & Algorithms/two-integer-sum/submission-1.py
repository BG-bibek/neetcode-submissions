class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        remain={}
        for i in range(0, len(nums)):
            if nums[i] in remain:
                return [remain[nums[i]], i];
            r = target - nums[i];
            remain[r] = i
            
