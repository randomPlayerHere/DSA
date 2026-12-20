class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        result,count = [],0
        for i in range(len(nums)):
            count+=nums[i]
            result.append(count)
        return result