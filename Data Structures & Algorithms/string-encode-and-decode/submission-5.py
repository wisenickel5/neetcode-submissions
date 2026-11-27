class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""

        for s in strs:
            encoded_str += str(len(s)) + "#" + s
        return encoded_str

    def decode(self, s: str) -> List[str]:
        """
        Ex. s = "5#Hello5#World"
        """
        decoded_strs = []
        i = 0
        
        while i < len(s):
            j = i  # reset 2nd pointer
            while s[j] != "#":
                j += 1  # increment 2nd pointer till we find #
            
            # "#" found, extract slice after "#"
            length = int(s[i:j])
            start = j + 1
            end = start + length

            decoded_strs.append(s[start:end])

            i = end  # move 1st pointer to end
        return decoded_strs
