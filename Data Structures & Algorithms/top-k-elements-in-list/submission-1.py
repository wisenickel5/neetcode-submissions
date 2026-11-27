from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """
        Find topKFrequent by creating hash map of num, # of occurances,
        then iterating over the sorted hash k-times
        Time complexity: O(nlogn), Space Complexity: O(n)
        """
        # Create hash map for # of occurances for each element, O(n)
        hash_map = defaultdict(int)
        for n in nums:
            hash_map[n] += 1
        
        # Sort the hash map, worst case O(nlogn)
        sorted_hash = dict(
            sorted(
                hash_map.items(), 
                key=lambda item: item[1],
                reverse=True
            )
        )
        
        # Iterate over sorted hash map, up to k, O(k)
        sorted_keys = list(sorted_hash.keys())
        k_freq = []
        for n in sorted_keys[0:k]:
            k_freq.append(n)
        
        return k_freq
