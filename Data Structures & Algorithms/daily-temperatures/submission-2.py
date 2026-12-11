class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []#hold index that sitll wati for warmer. lowest at end

        for i in range(len(temperatures)):
            curr = temperatures[i]#temperature
            while stack and curr > temperatures[stack[-1]]:#remove from end until the curr <= the coolest
                index = stack.pop()
                days = i - index
                res[index] = days
            stack.append(i)#put it at the end
        
        return res#do not need to worry aobut whats left in stack since res is intiailzied with 0s (calloc)




        