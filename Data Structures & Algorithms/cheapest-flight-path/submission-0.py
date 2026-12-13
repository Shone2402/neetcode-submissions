class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        
        inf=float("inf")
        dist=[inf for i in range(n)]
        dist[src]=0

        for i in range(k+1):
            prev = dist[:] 
            for u,v,w in flights:
                if prev[u]==inf:
                    continue
                if dist[v]>w+prev[u]:
                    dist[v]=w+prev[u]

           

        
        if dist[dst]==inf:
            return -1
        return dist[dst]

            