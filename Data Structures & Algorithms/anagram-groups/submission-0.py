class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq = {}
        for i in range(len(strs)):
            sort = sorted(strs[i])
            key = "".join(sort)
            if key in freq:
                freq[key].append(strs[i])
            else:
                freq[key] = [strs[i]]
        return list(freq.values())

