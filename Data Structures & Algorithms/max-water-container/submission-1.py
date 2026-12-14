class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # area = min(i, j) * abs(j - i)
        # 1 pointer at front 1 at back
        # the goal is to close these 2 pointers which is gonna reduce abs(j-i)
        # so we only close if the min height increase
        # but how do we know if there'll be a super high bar after a super low bar?
        # so we wanna move the pointer of the lower height value

        i, j = 0, len(heights) - 1
        maxArea = 0
        
        while i < j:
            area = min(heights[i], heights[j]) * (j - i)
            maxArea = max(area, maxArea)
            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1
        
        return maxArea