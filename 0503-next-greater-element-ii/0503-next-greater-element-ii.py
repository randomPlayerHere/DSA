class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        mstack = nums[::-1]
        result = []
        for i in range(len(nums)-1, -1, -1):
            while mstack and mstack[-1] <= nums[i]:
                mstack.pop()
            if not mstack:
                result.append(-1)
            else:
                result.append(mstack[-1])
            mstack.append(nums[i])
        return result[::-1]
