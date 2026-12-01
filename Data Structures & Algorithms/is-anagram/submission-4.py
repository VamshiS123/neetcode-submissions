class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # create hashmap 1 and 2
        # loop through each of the strs, and have key be the letter and value be how many times that letter appears
        # if the hashmaps match then return True else False

        s_map = {}
        t_map = {}

        for char in s:
            if char not in s_map:
                s_map[char] = 1
            s_map[char] += 1
        
        for char in t:
            if char not in t_map:
                t_map[char] = 1
            t_map[char] += 1

        if s_map == t_map:
            return True
        else:
            return False