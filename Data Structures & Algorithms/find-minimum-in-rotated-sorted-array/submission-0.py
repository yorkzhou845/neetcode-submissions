class Solution:
    def findMin(self, nums: List[int]) -> int:
        #min is

        p1 = 0
        p2 = len(nums) - 1

        while p1 < p2:
            mid = p1 + (p2-p1)//2
            
            if nums[mid] > nums[p2]:
                p1 = mid + 1
            else:
                p2 = mid
        
        return nums[p1]
