class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        l = []
        for i in range(len(strs[0])):
            for j in range(1, len(strs)):
                if i >= len(strs[j]) or strs[0][i] != strs[j][i]:
                    return "".join(l)
            l.append(strs[0][i])
        return "".join(l)   

                    
        