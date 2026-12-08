class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for i in nums:
            freq[i] += 1
        sortedNums = sorted(freq.items(), key=lambda f: f[1])
        res = []
        for i in range(k):
            res.append(sortedNums[-i-1][0])

        return res