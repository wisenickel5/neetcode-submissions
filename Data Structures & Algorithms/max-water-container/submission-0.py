class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """
        Max amount of water = most area = < base*height
        Height = 2D graph where base = index and height = heights[i]
        
        Approach
        Two pointers: iterate until heighst[i] and heights[j] give largest area,
        Increment or decrement which ever pointer has the smaller height, to 
        potentially increase the area.

        Example: height = [1,7,2,5,4,7,3,6]
        """
        i = 0
        j = len(heights) - 1
        most_water = 0

        while i < j:
            water = (j - i) * min(heights[i], heights[j])
            most_water = max(most_water, water)
            
            if heights[i] < heights[j]:  # Increment pointer with smaller height
                i += 1
            elif heights[i] > heights[j]:
                j -= 1
            else:  # If equal, move either pointer (can be condensed)
                j -= 1 
        
        return most_water