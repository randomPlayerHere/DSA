class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        if k == len(num):
            return '0'
        stack = []
        for c in num:
            while stack and k>0 and int(c)<int(stack[-1]):
                k-=1
                stack.pop()
            stack.append(c)
        
        result = "".join(stack)
        
        if k>0:
            result = result[:len(result)-k]
        
        result = result.lstrip('0')
        return result if result else '0'

