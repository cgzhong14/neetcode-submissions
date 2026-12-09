class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxArea = 0
        l = 0
        r = len(heights) - 1
        while l<r:
            curArea = min(heights[r],heights[l]) * (r-l)
            if heights[l] <= heights[r]:
                l+=1
            else:
                r-=1
            maxArea = max(curArea,maxArea)
        return maxArea