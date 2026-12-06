class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        """
        sliding window: optimal, using hashmap
        Example: s = "abcabcbb"
        """
        ss_map = {}
        l, result = 0, 0

        for r in range(len(s)):
            if s[r] in ss_map:  # skips on r = 0
                l = max(ss_map[s[r]] + 1, l)
            
            ss_map[s[r]] = r
            win_len = r - l + 1
            result = max(result, win_len)
        return result