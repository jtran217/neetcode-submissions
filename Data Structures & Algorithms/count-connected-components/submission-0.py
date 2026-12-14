class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        count = 0
        adj = {i:[] for i in range(n)}
        for n1,n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)
        
        visited = set()

        def dfs(node):
            if node in visited:
                return False
            visited.add(node)

            for neighbour in adj[node]:
                dfs(neighbour)
            
            return True
        
        for i in range(n):
            if dfs(i):
                count +=1

        return count

