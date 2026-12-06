class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        Sliding window technique
        """
        c_set = set()
        l, result = 0, 0

        for r in range(len(s)):
            while s[r] in c_set:  # skips on r == 0
                c_set.remove(s[l])
                l += 1
            
            c_set.add(s[r])
            win_len = r - l + 1
            result = max(result, win_len)
        
        return result