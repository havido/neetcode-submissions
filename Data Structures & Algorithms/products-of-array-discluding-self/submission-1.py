class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # 1 2 4 6 -> 1 2 8 48 | 48 48 24 6

        prefix, suffix = [0] * len(nums), [0] * len(nums)

        curr = 1
        for i in range(len(nums)):
            curr *= nums[i]
            prefix[i] = curr

        curr = 1
        for i in range(len(nums)-1, -1, -1):
            curr *= nums[i]
            suffix[i] = curr

        res = [0] * len(nums)
        for i in range(len(nums)):
            if i == 0:
                res[i] = suffix[i+1]
            elif i == len(nums) - 1:
                res[i] = prefix[i-1]
            else:
                res[i] = prefix[i-1] * suffix[i+1]
        
        return res