class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        m = len(potions)
        res = []
        
        for spell in spells:
            low, high = 0, m - 1
            while low <= high:
                mid = (low + high) // 2
                if spell * potions[mid] >= success:
                    high = mid - 1
                else:
                    low = mid + 1
            res.append(m - low)
            
        return res
