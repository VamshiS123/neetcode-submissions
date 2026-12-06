class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = {}
        
        for string in strs:

            arr = [0] * 26

            for char in string:
                letter = ord(char) - ord('a')
                arr[letter] += 1
            
            freq = tuple(arr)

            if freq not in res:
                res[freq] = []
            res[freq].append(string)

        
        return list(res.values())




            


            