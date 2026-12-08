class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for i in nums:
            freq[i] += 1
        
        bucket = [[] for _ in range(len(nums) + 1)]
        for f, count in freq.items():
            if not bucket[count]:
                bucket[count] = []
            bucket[count].append(f)
        
        res = []
        for i in range(len(bucket) - 1, 0, -1):
            for b in bucket[i]:
                res.append(b)
                if len(res) == k:
                    return res
        return []
