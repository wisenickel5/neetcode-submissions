class Solution:
    def hasDuplicate_bruteForce(self, nums: List[int]) -> bool:
        """
        Time Complexity: O(n^2), Space Complexity: O(1)
        Check every number against each other
        """
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False
    

    def hasDuplicate_sorting(self, nums: List[int]) -> bool:
        """
        Time Complexity: O(nlogn), Space Complexity: O(1)
        Sort then check if each pair of nums are the same
        """
        nums = sorted(nums)
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                return True
        return False


    def hasDuplicate_hashSet(self, nums: List[int]) -> bool:
        """
        Time Complexity: O(n), Space Complexity: O(n) (for hash set)
        Iterate through each number and check if its been seen
        """
        seen = set()
        for n in nums:
            if n in seen:
                return True
            seen.add(n)
        return False

    
    def hasDuplicate(self, nums: List[int]) -> bool:
        """
        Time Complexity: O(n), Space Complexity: O(n)
        Convert list to hash set, compare size to original list
        """
        return len(set(nums)) < len(nums)





