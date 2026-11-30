class Solution:
    def isAlphaNum(self, c) -> bool:
        """
        Custom .isalnum(). `ord()` returns ASCII value for character.
        """
        return (
            ord('A') <= ord(c) <= ord('Z') or
            ord('a') <= ord(c) <= ord('z') or
            ord('0') <= ord(c) <= ord('9')
        )


    def isPalindrome(self, s: str) -> bool:
        """
        Constraints: Use O(n) time complexityO(1) memory 
        AND can't use Python's .isalnum() built in!
        """
        left = 0
        right = len(s) - 1

        while left < right:
            while left < right and not self.isAlphaNum(s[left]):
                left += 1
            while right > left and not self.isAlphaNum(s[right]):
                right -= 1
            
            if s[left].lower() != s[right].lower():
                return False
            
            left += 1
            right -= 1

        return True



        