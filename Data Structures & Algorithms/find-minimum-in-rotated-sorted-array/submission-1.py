class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        lo,hi=0,len(nums)-1
        while lo < hi:                 # stop when one candidate is left
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:   # drop is to the right of mid
                lo = mid + 1
            else:                      # mid..hi sorted: min is mid or left of it
                hi = mid               # not mid - 1, mid may be the answer
        return nums[lo]