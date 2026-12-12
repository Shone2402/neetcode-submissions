from functools import cache

class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        
        #sys.setrecursionlimit(1 << 16)   # a snake path can be up to m*n deep
        R,C = len(matrix),len(matrix[0])

        @cache
        def dfs(r:int,c:int):
            best=1

            for nr,nc in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
                if 0<=nr<R and 0<=nc<C and matrix[nr][nc]>matrix[r][c]:
                    best=max(best,1+dfs(nr,nc))
            return best

        ans = max([dfs(r,c) for r in range(R) for c in range(C)])
        return ans