from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        This approach groups anagrams by canonical structure, meaning that
        we normalize each word (by sorting), creating a unique key for 
        a hashmap, and append the corresponding entry
        """
        # defaultdicts to avoid extra case creating empty list
        groups = defaultdict(list)

        for s in strs:
            # create a tuple from a sorted string
            key = tuple(sorted(s))
            groups[key].append(s)

        # return list of dict values
        return list(groups.values())
        