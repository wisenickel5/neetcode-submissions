class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:        
        for i in range(len(nums)):
            for idx, n in enumerate(nums):
                if idx == i:
                    continue
                if nums[i] + n == target:
                    return [i, idx]
