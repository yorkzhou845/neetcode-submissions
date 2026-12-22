import heapq
from collections import deque


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        queue = deque()#(remaining freq, time when ready)
        #freq stored in heap
        freq = {}
        for task in tasks:
            freq[task] = freq.get(task, 0) + 1
        heap = [-freq for freq in freq.values()]#max heap greedy
        heapq.heapify(heap)
        time = 0
        while heap or queue:
            while queue and queue[0][1] == time:#if there is a queue, short circuit
                heapq.heappush(heap, queue.popleft()[0])#push the frequency into the heap of the first available
            if not heap:
                time = queue[0][1]#can jump directly to the next time
                continue
            elif (curr:=heapq.heappop(heap)) + 1 == 0:#if the freq is after is 0 do not process it anymore
                time += 1
                continue
            queue.append((curr+1, time+n+1))#add 1 to curr since the vals freq are negative
            time+=1
        
        return time





        