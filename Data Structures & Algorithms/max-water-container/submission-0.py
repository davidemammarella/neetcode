class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_units = 0
        i, j = 0, len(heights)-1

        while i<j:
            width = j - i
            height = min(heights[i], heights[j])
            units = width * height

            if units >= max_units:
                max_units = units

            if heights[j]<heights[i]:
                j -= 1
            else:
                i += 1
        
        return max_units