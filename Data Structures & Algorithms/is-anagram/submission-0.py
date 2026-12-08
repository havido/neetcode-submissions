class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        alphabet = [0] * 26
        for c in s:
            alphabet[ord(c)-ord('a')] += 1
        for c in t:
            alphabet[ord(c)-ord('a')] -= 1
        for a in alphabet:
            if a != 0:
                return False
        else:
            return True