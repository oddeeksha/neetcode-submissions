class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        shortest_word = strs[0]
        for word in strs:
            if len(word) < len(shortest_word):
                shortest_word = word
        common_prefix = ""
        for i in range(len(shortest_word)):
            for j in range(len(strs)):
                if strs[j][i] != shortest_word[i]:
                    return common_prefix
            common_prefix += shortest_word[i]
        return common_prefix