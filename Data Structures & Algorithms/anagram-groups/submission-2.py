class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # loop through the lists of strings and then loops through the word, and each char to a 


        res = {}

        for string in strs:

            order = [0] * 26

            for char in string:
                m = ord(char) - ord('a')
                order[m] += 1
            
            new = tuple(order)

            if new not in res:
                res[new] = []
            res[new].append(string)
        
        return list(res.values())
            


            