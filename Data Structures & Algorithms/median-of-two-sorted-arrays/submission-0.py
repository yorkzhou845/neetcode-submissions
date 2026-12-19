class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        #left is m+n/2 elements
        #max of left partiison per list must be less than the min of both paritison right partision per list
        #and the amount of elements must sum up to m+n/2
        #1. Time complexity: Binary searching the smaller array gives (O(log(min(m,n)). 2. Simpler boundary handling: Every possible partition in the smaller array has a corresponding valid partition position in the larger array. Searching the larger array could produce out-of-bounds partition indices in the smaller array.\
        #searching over partition positions, not just existing array indices.
        A, B = nums1, nums2
        if len(A) > len(B):#swap
            A, B = B, A
        p1 = -1#checking for places to place a bar, not accessing indexes. can have partitino of 0
        p2 = min(len(A), len(B)) - 1
        total = len(A) + len(B)
        median = (total-2)//2#median index total
        even = not (total % 2)

        while p1 <= p2:
            A_index = p1 + (p2-p1)//2
            A_right = A[A_index+1] if A_index+1 <= len(A)-1 else float("inf")#right side empty
            A_left = A[A_index] if A_index >= 0 else float("-inf")#left side empty
            B_index = median - A_index - 1#0 represnets and item
            #need to cnosider positino in entire array
            B_right = B[B_index+1] if B_index+1 <= len(B)-1 else float("inf")
            B_left = B[B_index] if B_index >= 0 else float("-inf")

            if A_left <= B_right and B_left <= A_right:#max left and min right
                val = min(A_right, B_right) #need the lowest of the right because integer divisino puts the extra in the top 5->2,3 and numbers roud down
                if even: return (val + max(A_left, B_left))/2#average the 2 around the median
                else: return val
                
            elif A_left > B_right:#to far to the right
                p2 = A_index-1
            elif B_left > A_right:#to far to the left
                p1 = A_index+1
        





