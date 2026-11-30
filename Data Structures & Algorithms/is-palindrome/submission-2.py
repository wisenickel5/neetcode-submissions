class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_list = [c.lower() for c in s if c.isalnum()]
        
        if s_list == s_list[::-1]:
            return True
        return False
        