class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freqa = [0] * 26

        for s in s1:
            bob = ord(s) - ord('a')
            freqa[bob] += 1
        
        l = 0
        freqb = [0] * 26

        for r in range(len(s2)):
            bob = ord(s2[r]) - ord('a')
            freqb[bob] += 1
            window = r - l + 1
            if window == len(s1):
                if freqa == freqb:
                    return True
                else:
                    bob = ord(s2[l]) - ord('a')
                    freqb[bob] -= 1
                    l += 1
        
        return False



