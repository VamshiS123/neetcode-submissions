class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        setofnums = set(nums)
        res = 0

        for num in setofnums:
            if num-1 not in setofnums:
                high = 1
                n = num + 1
                while n in setofnums:
                    n += 1
                    high += 1
                res = max(res, high)

        return res

                