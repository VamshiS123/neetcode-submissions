class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cnt = {}

        for num in nums:
            if num in cnt:
                cnt[num] += 1
            else:
                cnt[num] = 1

        freq = []
        
        for i in range(len(nums)+1):
            freq.append([])
        
        for i, cnt in cnt.items():
            freq[cnt].append(i)

        res = []
        for i in range(len(freq)-1, 0, -1):
            
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res
        