class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        n = len(heights)
        def smaller(default_value, *range_args):
            stack = []
            result = []
            for i in range(*range_args):
                while stack and heights[i] <= heights[stack[-1]]:
                    stack.pop()
                if not stack:
                    result.append(default_value)
                else:
                    result.append(stack[-1])
                stack.append(i)
            return result

        next_small = smaller(n,len(heights)-1,-1,-1)
        next_small = next_small[::-1]
        prev_small = smaller(-1, 0,len(heights))

        max_area = 0

        for i in range(len(heights)):
            width = next_small[i] - prev_small[i] -1
            max_area = max(width*heights[i], max_area)
        return max_area

