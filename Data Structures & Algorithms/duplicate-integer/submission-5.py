class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # make a hashset
        # loop through the array
        # if num in array return True else add it to set
        # return False if the loop goes through

        seen = set()

        for num in nums:
            if num in seen:
                return True
            else:
                seen.add(num)
            
        return False

