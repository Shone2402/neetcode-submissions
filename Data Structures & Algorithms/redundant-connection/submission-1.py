class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        
        n=len(edges)
        parent=list(range(n+1))
        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x

        for a,b in edges:

            p1,p2 = find(a),find(b)
            if p1==p2:
                return [a,b]

            parent[p1]=p2
            
        return []
