class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights)-1
        smaller, area, max_area = 0, 0, 0

        while l < r:
            if heights[l] < heights[r]:
                smaller = heights[l]
                area = smaller * (r-l)
                l += 1
            else:
                smaller = heights[r]
                area = smaller * (r-l)
                r -= 1

            max_area = max(area, max_area)
        
        return max_area
