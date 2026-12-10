class Solution:
    def isAnagram_sorting(self, s: str, t: str) -> bool:
        """
        Time Complexity = O(nlogn + mlogm), Space Complexity: O(n + m)
        """
        if len(s) != len(t):
            return False
        
        return sorted(s) == sorted(t)

    
    def isAnagram_hashMap(self, s: str, t: str) -> bool:
        """
        Time Complexity = O(n+m), Space Complexity: O(1) (At most 26 characters)
        """
        if len(s) != len(t):
            return False
        
        s_map, t_map = {}, {}

        for i in range(len(s)):
            s_map[s[i]] = s_map.get(s[i], 0) + 1
            t_map[t[i]] = t_map.get(t[i], 0) + 1

        return s_map == tmap
    

    def isAnagram(self, s: str, t: str) -> bool:
        """
        Time Complexity = O(n+m), Space Complexity: O(1)
        """
        if len(s) != len(t):
            return False

        freq = [0] * 26
        for i in range(len(s)):
            s_idx = ord(s[i]) - ord('a')
            t_idx = ord(t[i]) - ord('a')
            
            freq[s_idx] += 1
            freq[t_idx] -= 1


        for v in freq:
            if v != 0:
                return False
        return True






