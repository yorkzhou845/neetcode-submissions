import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        #max heap and pop

        heap = [-stone for stone in stones]
        heapq.heapify(heap)#max heap

        while len(heap) >= 2:
            x = -heapq.heappop(heap)#larger
            y = -heapq.heappop(heap)#smaller

            res = x - y
            if res == 0: continue

            heapq.heappush(heap, -res)#need another negative becasue max heap

        
        return -heap[0] if heap else 0
        