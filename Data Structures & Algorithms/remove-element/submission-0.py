class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        keep = 0

        for i in range(len(nums)):
            if nums[i] != val:
                nums[keep] = nums[i]
                keep += 1

        return keep

