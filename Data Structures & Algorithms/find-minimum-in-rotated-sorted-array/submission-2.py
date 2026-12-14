class Solution:
    def findMin(self, nums: List[int]) -> int:
        # brute force: iterate through the string and find min num
        # log n solution: consider the pivot point to be min
            # when we pick a number, there's 2 cases:
                # left: if left > num: num is min
                # right: if right < num: num is min
                # if curr num is not min, look at the two ends
                # if right end is smaller than curr num: pivot point is on right side
                # else left side
        
        if len(nums) == 1:
            return nums[0]

        l, r = 0, len(nums)-1

        while l <= r:
            mid = l + (r - l) // 2
            print(nums[mid])
            # check if mid is min
            if mid > 0 and nums[mid-1] > nums[mid]:
                return nums[mid]
            elif mid < len(nums)-1 and nums[mid+1] < nums[mid]:
                return nums[mid+1]
            
            # else eliminate one half
            if nums[l] > nums[mid]:
                r = mid - 1
            elif nums[r] < nums[mid]:
                l = mid + 1
            else:
                return nums[mid-1]

            
        return nums[mid]