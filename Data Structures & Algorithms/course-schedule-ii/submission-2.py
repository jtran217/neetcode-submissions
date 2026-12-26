class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        res = []
        visited,cycle = set(), set()

        adj = {i:[] for i in range(numCourses)}

        for n1,n2 in prerequisites:
            adj[n1].append(n2)
        

        def dfs(crs):
            if crs in cycle:
                return False
            if crs in visited:
                return True
            
            cycle.add(crs)

            for i in adj[crs]:
                if dfs(i) == False:
                    return False
            cycle.remove(crs)
            visited.add(crs)
            res.append(crs)
            return True
        
        for i in range(numCourses):
            if dfs(i) == False:
                return []
        return res