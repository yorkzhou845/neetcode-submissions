import heapq

class MedianFinder:

    def __init__(self):
        self.min_heap = []#store upper half. [0] is the lowest upper half
        self.max_heap = []#store lower  half. [0] is the highest lower half

    def addNum(self, num: int) -> None:
        #insertion
        if not self.min_heap:#longer
            heapq.heappush(self.min_heap, num)
        elif num < self.min_heap[0]:
            heapq.heappush(self.max_heap, -num)#push in negative vals to create max heap
        else:#elif num >= -self.max_heap[0]:#self.min_heap will have more on odd lengths. mimic the rounding down behavior
            heapq.heappush(self.min_heap, num)
        """
        not needed since would rebalance anyways
        elif not self.max_heap:
            heapq.heappush(self.max_heap, -num)
        """
        #rebalnace
        if (len(self.max_heap)-len(self.min_heap)) > 0: #upper should take the extra on odd
            popped = heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, -popped)#need to negate the negative
        elif (len(self.min_heap)-len(self.max_heap)) > 1:#rebalance. min will always be greater
            popped = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -popped)#push in the negative
        

    def findMedian(self) -> float:
        if (len(self.min_heap) + len(self.max_heap)) % 2:#odd
            return self.min_heap[0]#put more in the upper
        else:#even so return mean of center 2
            return (self.min_heap[0] + -self.max_heap[0]) / 2
        
        