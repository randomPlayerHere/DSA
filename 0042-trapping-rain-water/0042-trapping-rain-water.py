class Solution:
    def trap(self, height: list[int]) -> int:
        l,r = 0,len(height)-1
        lmax,rmax = 0,0
        result = 0
        while l<r:
            lmax = max(height[l], lmax)
            rmax = max(height[r], rmax)
            if lmax<=rmax:
                result+= lmax-height[l]
                l+=1
            else:
                result += rmax-height[r]
                r-=1
        return result
