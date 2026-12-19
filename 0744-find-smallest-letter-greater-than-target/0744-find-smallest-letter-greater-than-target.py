class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        low,high = 0 ,len(letters)-1
        result = letters[0]
        while high>=low:
            mid = (low+high)//2
            if ord(letters[mid]) > ord(target):
                result = letters[mid]
                high = mid-1
            else:
                low = mid+1
        return result


