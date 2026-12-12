from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.seen=defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.seen[key].append((timestamp, value))

    #returns the most recently stored value for that key at or before the requested timestamp.
#It does not require an exact timestamp match.
#first timestamp strictly greater than the target:
    def get(self, key: str, timestamp: int) -> str:
        
        values = self.seen[key]
        if not values or timestamp < values[0][0]:
            return ""
        p1 = 0
        p2 = len(values) - 1

        while p1 < p2:
            mid = p1 + (p2-p1+1)//2#infinite when only two elements remain
            #if the midpoint is greater than the target, it is invalid. Discard it using p2 = mid - 1 
            #else the midpoint is valid. Retain it using p1 = mid.
            if timestamp < values[mid][0]:#at or below is good
                p2 = mid - 1
            else:
                p1 = mid
        
        return values[p1][1]







        
