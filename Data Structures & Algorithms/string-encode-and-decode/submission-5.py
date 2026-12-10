class Solution:

    def encode(self, strs: List[str]) -> str:
        enc = []
        for s in strs:
            enc.append(str(len(s)))
            enc.append("#")
            enc.append(s)
        return "".join(enc)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#": # check length
                j += 1
            # at length
            length = int(s[i:j])
            curr = []
            i = j + 1
            while i - j <= length:
                curr.append(s[i])
                i += 1
            res.append("".join(curr))
        return res

        