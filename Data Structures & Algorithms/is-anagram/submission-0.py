class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Base cases
        s_len = len(s)
        t_len = len(t)

        if s_len != t_len:
            return False
        if s_len == 0 and t_len == 0:
            return True

        # 
        s_set = set(s)
        s_dict = {l: 0 for l in s_set}
        for l in s:
            s_dict[l] += 1

        t_set = set(t)
        t_dict = {l: 0 for l in t_set}
        for l in t:
            t_dict[l] += 1

        if s_dict == t_dict:
            return True
        return False
        