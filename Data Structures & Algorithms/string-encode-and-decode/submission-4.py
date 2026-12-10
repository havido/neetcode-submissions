class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += (s + '\n')
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        curr_s = ""
        for c in s:
            if not c == '\n':
                curr_s += c
            else:
                decoded.append(curr_s)
                curr_s = ""
        return decoded