class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        dq = deque()
        n,m = len(grid),len(grid[0])
        vis = [[n*m] * m for _ in range(n)]

        fresh=0
        for i in range(n):
            for j in range(m):
                if grid[i][j]==2:
                    dq.append((i,j))
                    vis[i][j]=0
                if grid[i][j]==1:
                    fresh+=1

        dirs = ((1,0),(-1,0),(0,1),(0,-1))
       
        while(dq):
            i,j = dq.popleft()
           
            
            for dr,dc in dirs:
                r,c=i+dr,j+dc
               
                    
                if 0<=r<n and 0<=c<m and grid[r][c]==1 and vis[r][c]>vis[i][j]:
                   
                    vis[r][c]=min(vis[r][c],vis[i][j]+1)
                    grid[r][c]=2
                    
                    dq.append((r,c))
               

        ans=0
        
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    return -1
                if grid[i][j]==2:
                    ans=max(ans,vis[i][j])
            
       
        
        return ans

                
