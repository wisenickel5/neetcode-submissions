class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        """
        Constraint: Can't sort, O(nLogn) > O(n)
        Example: nums = [1, 2, 3, 4, 10, 11, 12]
        """
        num_set = set(nums)
        longest = 0

        for n in nums:
            if (n - 1) not in num_set:  # check if start of sequence
                length = 0
                while (n + length) in num_set:  # while 1 + n is in num_set, increase length of sequence
                    length += 1
                longest = max(length, longest)  # check if its the longest seqence so far
        return longest
