from collections import defaultdict

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash_map = defaultdict(int)
        for i in nums:
            hash_map[i] += 1
        
        vals = hash_map.values()
        for v in vals:
            if v > 1:
                return True
        return False