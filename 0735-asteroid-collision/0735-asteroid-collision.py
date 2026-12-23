class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        mstack = []
        for i in asteroids:
            while mstack and i<0 and mstack[-1]>0:
                diff = mstack[-1] + i
                if diff<0:
                    mstack.pop()
                elif diff>0:
                    i=0
                else:
                    mstack.pop()
                    i=0
            if i:
                mstack.append(i)
        return mstack