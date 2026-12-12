class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        mx_jump=nums[0]
        for i in range(1,len(nums)):
            if i>mx_jump:
                return False
            mx_jump=max(mx_jump,i+nums[i])
    
        return True
        