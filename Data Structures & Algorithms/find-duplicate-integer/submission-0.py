class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        def count_low(x):
            count=0
            for num in nums:
                if num<=x:
                    count+=1
            return count

        lo,hi=0,len(nums)-1
        while lo<hi:
            mid=(lo+hi)//2
            if count_low(mid)>mid:
                hi=mid
            else:
                lo=mid+1
        return lo