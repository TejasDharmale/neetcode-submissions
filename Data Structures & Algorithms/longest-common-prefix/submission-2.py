class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        a = []
        for i,ch in enumerate(strs[0]):
            for word in strs[1:]:
                if i>=len(word) or ch != word[i]:
                    return "".join(a)
            a.append(ch)
        
        return "".join(a)
