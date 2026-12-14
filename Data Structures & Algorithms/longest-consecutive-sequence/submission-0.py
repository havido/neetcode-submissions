class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # sorted: O(nlogn)

        # map:
        # put all elements into a map, (value is length) <- no need
        # for each key in the map:
            # find the element 1 smaller
            # if found, increase length by 1, delete key from map, continue finding
            # if not found, do the same loop with element 1 larger

        # keep track of longest consecutive sequence so far
        # go until there's no more unexplored key

        numSet = set()
        for n in nums:
            numSet.add(n)

        maxLen = 0

        while numSet:
            currLen = 1
            curr = numSet.pop()
            nxt = curr - 1
            while nxt in numSet:
                currLen += 1
                numSet.remove(nxt)
                nxt -= 1
            nxt = curr + 1
            while nxt in numSet:
                currLen += 1
                numSet.remove(nxt)
                nxt += 1
            maxLen = max(maxLen, currLen)

        return maxLen