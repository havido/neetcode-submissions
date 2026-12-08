class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = defaultdict(list)
        for s in strs:
            ss = "".join(sorted(s))
            m[ss].append(s)
        res = []
        for l in m:
            res.append(m[l])
        return res