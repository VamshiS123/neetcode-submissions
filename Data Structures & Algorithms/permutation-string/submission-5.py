class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freqa = [0] * 26

        for s in s1:
            idx = ord(s) - ord('a')
            freqa[idx] += 1
        
        l = 0
        freqb = [0] * 26

        for r in range(len(s2)):
            idx = ord(s2[r]) - ord('a')
            freqb[idx] += 1
            window = r - l + 1
            if window == len(s1):
                if freqa == freqb:
                    return True
                else:
                    idx = ord(s2[l]) - ord('a')
                    freqb[idx] -= 1
                    l += 1
        
        return False



