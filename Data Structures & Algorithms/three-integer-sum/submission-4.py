class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i in range(len(nums)):
            if nums[i] > 0: break
            if i > 0 and nums[i] == nums[i-1]: continue

            p2 = i + 1
            p3 = len(nums) - 1

            while p2 < p3:
                total = nums[i] + nums[p2] + nums[p3]

                if total < 0: p2 += 1
                elif total > 0: p3 -= 1
                else:
                    res.append([nums[i], nums[p2], nums[p3]])
                    p2 += 1
                    p3 -= 1

                    while p2 < p3 and nums[p2] == nums[p2 - 1]:
                        p2 += 1
                    
                    while p2 < p3 and nums[p3] == nums[p3 + 1]:
                        p3 -= 1
        return res