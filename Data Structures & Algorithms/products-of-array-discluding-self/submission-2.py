from math import prod

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        """
        Example Walk Through:
                               Input = [1, 2, 3, 4]
                              Output = [1, 1, 1, 1]
           Output array, Prefix pass = [1, 1, 2, 6]
          Output array, Postfix pass = [ , , 8, 6]
                              Output = [24, 12, 8, 6]
        """
        output = [1] * len(nums)
        prefix = 1
        for i in range(len(nums)):  # i=0, i=1, i=2, i=3
            output[i] = prefix      # =1, =1, =2, =6
            prefix *= nums[i]       # pre=1*1, pre=1*2, pre=2*3, pre=6*4 (not used)
        
        postfix = 1
        for i in range(len(nums)-1, -1, -1): # i=3, i=2, i=1, i=0
            output[i] *= postfix             # =6*1, =2*4, =1*12, =1*24
            postfix *= nums[i]               # post=1*4, post=4*3, post=12*2, post=24*1
        
        return output