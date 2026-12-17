class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)

        while l < r:
            k = (l + r) // 2

            hours = 0
            for num in piles:
                hours += -(-num // k)

            if hours <= h:
                r = k
            else:
                l = k + 1

            print(l, r)

        return l
