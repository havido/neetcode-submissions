class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # one approach: sort all words, put in map, whenever a word of the same sorted counterpart exists, add to that list
        # n is len(word), m is len(list)
        # to sort a word, O(nlogn), so O(m*nlogn)

        # but instead of sorting, for each word, we could have a tuple of each letter's occurence, and that'd be our map's key
        # so O(n*m)

        m = defaultdict(list)
        
        for s in strs:
            alph = [0] * 26
            for c in s:
                alph[ord(c) - ord('a')] += 1
            m[tuple(alph)].append(s)
            
        return list(m.values())