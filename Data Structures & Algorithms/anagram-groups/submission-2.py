class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {}
        curr = {}

        for s in strs:
            key = "".join(sorted(s))#use timsort to sort in c
            seen[key] = seen.get(key, []) + [s]
        
        return list(seen.values())
        