class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        q = deque([])
        result = []
        for i in range(len(nums)):
            if q and q[0] <= i-k:
                q.popleft()

            while q and nums[i] > nums[q[-1]]:
                q.pop()

            q.append(i)

            if i>=k-1:
                result.append(nums[q[0]])
        return result


