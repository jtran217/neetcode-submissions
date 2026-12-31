class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxBananna = max(piles)
        l,r = 1,maxBananna
        minAmount = maxBananna
        while l<=r:
            k = (l+r)//2

            totalTime = 0
            for pile in piles:
                totalTime += math.ceil(pile/k)
            if totalTime <= h:
                minAmount = k
                r = k - 1
            else:
                l = k + 1
        
        return minAmount
