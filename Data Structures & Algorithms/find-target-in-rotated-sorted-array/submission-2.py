class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # how do we know if where to look for rotated array? l > p: left side, r < p: right side, if none of them: array is normally sorted

        # observation: choose pivot point:
        # case 1: if target < pivot:
            # 1a: l < pivot:
                # 1a.1: l < target < pivot: left side
                # 1a.2: target < l < pivot: right side
            # 1b: l > pivot: left side

        # case 2: if target > pivot:
            # 2a: r > pivot:
                # 2a.1: r > target > pivot: right side
                # 2a.2: target > r > pivot: left side
            # 2b: r < pivot: right side

        # case 3: target == pivot: return

        l, r = 0, len(nums) - 1

        while l <= r:
            mid = l + (r-l)//2

            if target == nums[mid]:
                return mid

            elif target < nums[mid]:
                if nums[l] > nums[mid]:
                    r = mid - 1
                else:
                    if target >= nums[l]:
                        r = mid - 1
                    else:
                        l = mid + 1

            else:
                if nums[r] < nums[mid]:
                    l = mid + 1
                else:
                    if target <= nums[r]:
                        l = mid + 1
                    else:
                        r = mid - 1
        
        return -1