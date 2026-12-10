class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        max = 0
        for num in seen:#if it does not have a predecessor, it is ht ebeigning. iterate over seen not the og
            if num-1 in seen: continue

            temp = 1
            next = num+1
            while next in seen:
                next += 1
                temp +=1
            
            if temp > max: max = temp
        
        return max

