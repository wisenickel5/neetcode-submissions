class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        x + y + z = 0
        x + y = -z
        """
        nums = sorted(nums)
        trips = set()

        for i in range(len(nums)):
            j = i + 1
            k = len(nums) - 1
            target = 0 - nums[i]

            while j < k:
                if nums[j] + nums[k] == target:
                    trips.add(tuple([nums[i], nums[j], nums[k]]))
                    j += 1
                    k -= 1
                elif nums[j] + nums[k] < target:
                    j += 1
                elif nums[j] + nums[k] > target:
                    k -= 1
        
        return list(trips)
        