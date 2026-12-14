class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # whenever we encounter something in the table: check its index
        # if index larger than start -> dupe, move start, update index in table
        # if not larger than start -> already disposed, update index in table
        chars = {}
        start = 0
        res = 0
        
        for end in range(len(s)):
            if s[end] in chars and chars[s[end]] >= start:
                start = chars[s[end]] + 1
            chars[s[end]] = end
            res = max(res, end - start + 1)
            
        return res