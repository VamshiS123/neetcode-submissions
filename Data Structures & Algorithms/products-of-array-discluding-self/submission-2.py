class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)

        pre = [1] * n
        suf = [1] * n
        res = [1] * n


        for i in range(n):
            if i == 0:
                pre[i] = 1
            else:
                pre[i] = nums[i-1]*pre[i-1]
        

        for i in range(n-2, -1, -1):
            suf[i] = nums[i+1] * suf[i+1]

        for i in range(len(res)):
            res[i] = pre[i] * suf[i]

        return res

            



        