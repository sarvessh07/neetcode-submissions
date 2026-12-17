
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i = 0
        j = n - 1
        result = 0

        while i < j:
            breadth = j - i
            length = min(heights[i], heights[j])

            area = length * breadth

            result = max(result, area)

            if heights[i] < heights[j]:
                i += 1
            else:
                j -= 1

        return result
