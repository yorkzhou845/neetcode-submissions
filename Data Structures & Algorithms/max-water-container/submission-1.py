class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #area of (p2 - p1) * min(heights[p1], heights[p2])
        p1 = 0
        p2 = len(heights) - 1
        max = 0
        while p1 < p2:
            h1 = heights[p1]
            h2 = heights[p2]
            area = (p2-p1) * min(h1,h2)
            if area > max: max = area

            if h1 < h2:
                p1 += 1
            else:#neither bar can contribute a better area. if the next inner bar is greater in height, then still the current is limiting and the width decreases. if the next bar is less in height, then the area decreases so doesnt matter
                p2 -= 1
        
        return max

