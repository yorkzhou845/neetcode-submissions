class Solution:
    def search(self, nums: List[int], target: int) -> int:
        #at least 1 half must be sorted no matter waht
        #serach if the target is in the range of the sorted half. thi si the binary search part
        p1 = 0
        p2 = len(nums)-1

        while(p1 <= p2):
            mid = p1 + (p2-p1) // 2
            if nums[mid] == target: return mid
            elif nums[p1] <= nums[mid]:#left half is sorted
                if nums[p1] <= target < nums[mid]:#[nums[1], nums[mid])
                    p2 = mid - 1
                else:
                    p1 = mid + 1
            else:
                if nums[mid] < target <= nums[p2]:#(nums[mid], nums[p2]]
                    p1 = mid + 1
                else:
                    p2 = mid - 1
        return -1


