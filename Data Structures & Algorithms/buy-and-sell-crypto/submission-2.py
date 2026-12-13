class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        res = float('-inf')

        while r < len(prices):
            if prices[r] < prices[l]:
                l = r
            else:
                res = max(prices[r] - prices[l], res)
            r += 1
        
        return 0 if res == float('-inf') else res

        