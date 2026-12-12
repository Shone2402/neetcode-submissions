class Solution:
    def jump(self, nums: List[int]) -> int:
        
        i=1
        n=len(nums)
        if n==1:
            return 0;
        jumps=0
        reach=nums[0]
        while(i<len(nums)):
            curr_reach = reach
            for j in range(i,min(curr_reach+1,n)):
                reach=max(reach,j+nums[j])
            jumps+=1
            i=curr_reach+1
        return jumps
                