from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = defaultdict(int)
        for n in nums:
            hash_map[n] += 1
        
        sorted_hash = dict(
            sorted(
                hash_map.items(), 
                key=lambda item: item[1],
                reverse=True
            )
        )
        
        sorted_keys = list(sorted_hash.keys())
        k_freq = []
        for n in sorted_keys[0:k]:
            k_freq.append(n)
        
        return k_freq
