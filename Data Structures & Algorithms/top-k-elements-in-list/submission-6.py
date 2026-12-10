class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1

        freq = [[] for _ in range (len(nums) + 1)]#index represnet frequency, need +1 because an element can appear len(nums) time and index begins at 0

        for key, val in count.items():
            freq[val].append(key)
        
        res = []
        i = len(freq) - 1
        while len(res) < k:
            if freq[i]:
                for value in freq[i]:
                    res.append(value)
            i-=1
        return res