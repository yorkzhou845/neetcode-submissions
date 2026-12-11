class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #search on speeds. try each time
        p1 = 1
        p2 = max(piles)

        k = p1 + (p2-p1) // 2
        time = 0#sum
        while p1 < p2:#loop terminates when p1 == 2
            for pile in piles:
                time += -(-pile//k)
            if time > h:#not fast enough
                p1 = k+1
            else:# time <= h:#fast enough but keep the middle as feasible still
                p2 = k
            k = p1 + (p2-p1) // 2
            time = 0#need to reset
        return p2      