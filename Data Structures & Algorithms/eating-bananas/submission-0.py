class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low = 1
        high = max(piles)
        k = high
        while low <= high:
            mid = (low+high) // 2
            total_hrs = sum(math.ceil(p/mid) for p in piles)
            if total_hrs <= h:
                k = mid
                high = mid - 1
            else:
                low = mid + 1
        return k