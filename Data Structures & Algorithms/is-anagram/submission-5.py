class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tmap = {}
        smap = {}

        if len(s) != len(t):
            return False

        for char in s:
            if char in smap:
                smap[char] += 1
            else:
                smap[char] = 1
        
        for char in t:
            if char in tmap:
                tmap[char] += 1
            else:
                tmap[char] = 1
        
        if smap == tmap:
            return True
        else:
            return False