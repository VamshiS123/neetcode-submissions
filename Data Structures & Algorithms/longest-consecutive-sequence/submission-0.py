class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        st = set(nums)
        res = 0

        for num in nums:
            x = num
            count = 0
            if (x-1) not in st:
                while x in st:
                    count += 1
                    x += 1

            res = max(res, count)

        return res
                