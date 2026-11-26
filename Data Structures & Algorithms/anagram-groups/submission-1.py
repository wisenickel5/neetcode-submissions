from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        This approach 
        """
        # defaultdicts avoid having to check if key exisits before creating new entry
        groups = defaultdict(list)

        for s in strs:
            # create a tuple from a sorted string
            key = tuple(sorted(s))
            groups[key].append(s)

        # return list of dict values
        return list(groups.values())
        