class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        n = len(matrix[0])
        def largest_rectangle(nums):
            def smaller(nums,default_value, *range_args):
                stack = []
                result = [default_value] * n
                for i in range(*range_args):
                    while stack and nums[stack[-1]] >= nums[i]:
                        stack.pop()
                    if stack:
                        result[i] = stack[-1]
                    stack.append(i)
                return result
            prev_smaller = smaller(nums, -1, 0,n)
            next_smaller = smaller(nums, n, n-1, -1,-1)
            max_area = 0
            for i in range(n):
                width = next_smaller[i]-prev_smaller[i]-1
                area = width*nums[i]
                max_area = max(area,max_area)
            return max_area

        if not matrix:
            return 0

        n = len(matrix[0])
        nums = [0] * n
        max_area = 0

        for i in range(len(matrix)):
            for j in range(n):
                if matrix[i][j] == "1":
                    nums[j] += 1
                else:
                    nums[j] = 0
                    
            max_area = max(max_area, largest_rectangle(nums))

        return max_area
                
            