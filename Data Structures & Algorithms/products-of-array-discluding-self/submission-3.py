class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #product at target = product of everything to left * left * pdocut of everything to right * right
        
        left = [1] * len(nums)
        right = [1] * len(nums)

        for i in range(1, len(nums)):
            l = i
            r = len(nums)-1-i

            left[l] = left[l-1] * nums[l-1]
            right[r] = right[r+1]*nums[r+1]
        

        return list(map(lambda nl, nr: nl * nr, left, right))