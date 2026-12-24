class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:

        def mstack_result(condition, default_val, *range_args):
            mstack = []
            result = []
            for i in range(*range_args):
                while mstack and condition(nums[i], nums[mstack[-1]]):
                    mstack.pop()
                if not mstack:
                    result.append(default_val)
                else:
                    result.append(mstack[-1])
                mstack.append(i)
            return result

        n = len(nums)
        next_greatest = mstack_result(lambda x, y: x >= y, n, n - 1, -1, -1)
        prev_greatest_equal = mstack_result(lambda x, y: x > y, -1, n)
        next_smallest = mstack_result(lambda x, y: x <= y, n, n - 1, -1, -1)
        prev_smallest_equal = mstack_result(lambda x, y: x < y, -1, n)

        next_greatest.reverse()
        next_smallest.reverse()

        result = 0
        for i in range(len(nums)):
            result -= nums[i]*((i-prev_smallest_equal[i]) * (next_smallest[i]-i))
            result += nums[i]*((i-prev_greatest_equal[i])*(next_greatest[i]-i))
        return result



        


