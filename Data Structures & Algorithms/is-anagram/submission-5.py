class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): # optional as we are returning not freq_map instead of just True at the end. Study Pigeonhole principle.
            return False
        freq_map = {}
        for char in s:
            freq_map[char] = 1 + freq_map.get(char,0)

        for char in t:
            if char not in freq_map:
                return False
            freq_map[char] -=1
            if freq_map[char] == 0:
                del freq_map[char]
        return not freq_map
        
        