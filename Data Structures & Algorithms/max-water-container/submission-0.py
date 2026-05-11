class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights) - 1
        maxArea = 0

        while left < right:
            area = (right - left) * min(heights[right], heights[left])
            print(area)
            maxArea = max(area, maxArea)

            if heights[right] > heights[left]:
                left += 1
            else:
                right -= 1

        return maxArea