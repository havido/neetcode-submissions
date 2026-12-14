class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # greedy: find the longest sequence already and extend it?
        # sliding window: 
            # - at any point in time, keep track of all characters & each occurrences in a map
            # - if next character is the same most occurred character, or can be replaced (k > 0), then count
            # - otherwise if can't be replaced and is a diff character, move the window to the next character? and alter the occurrences in the table as necessary
            # - but wouldn't this be close to O(k*n) for something like "AAABCDEFG" and k==6?

        # formula: a longest sequence string is calculated by: length - maxFreq <= k

        freqs = defaultdict(int)
        start = 0
        maxFreq = 0
        res = 0

        for end in range(len(s)):
            freqs[s[end]] += 1
            maxFreq = max(maxFreq, freqs[s[end]])

            while (end - start + 1) - maxFreq > k:
                freqs[s[start]] -= 1
                start += 1
        
            res = max(res, end - start + 1)

        return res