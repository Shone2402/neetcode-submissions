class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        pq=[(0,k)]
        for u,v,w in times:
            adj[u].append((v,w))

        ans=0
        vis =[ float("inf") for i in range(n+1)]
        vis[0]=0

        vis[k]=0
        while(pq):
            time,node = heapq.heappop(pq)
            if time>vis[node]:
                continue
            for nei,w in adj[node]:
                if vis[nei]<=time+w:
                    continue
                vis[nei]=w+time
                heapq.heappush(pq,(w+time,nei))

     
        for time in vis:
            if time==float("inf"):
                return -1
            ans=max(ans,time)
        return ans