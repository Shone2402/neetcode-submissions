class Solution:
    def trap(self, height: List[int]) -> int:
        n=len(height)
        left_max=[0 for i in range(n)]
        right_max=[0 for i in range(n)]
        right_max[n-1]=height[n-1]
        left_max[0]=height[0]
        for i in range(1,n):
            right_max[n-1-i]=max(right_max[n-i],height[n-1-i])
        ans=0
        for i in range(1,n-1):
            left_max[i]=max(left_max[i-1],height[i])
            curr=min(left_max[i-1],right_max[i+1])-height[i]
            if curr>0:
                ans+=curr
        return ans
        