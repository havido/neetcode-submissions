class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for i in nums:
            freq[i] += 1
        
        bucket = [None] * (len(nums) + 1)
        for f in freq:
            if not bucket[freq[f]]:
                bucket[freq[f]] = []
            bucket[freq[f]].append(f)
        
        res = []
        i = -1
        while k > 0:
            while not bucket[i]:
                i -= 1
            for b in bucket[i]:
                res.append(b)
                k -= 1
            i -= 1

        return res
