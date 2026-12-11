class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        dic = defaultdict(list)
        for course, prereq in prerequisites:
            dic[course].append(prereq)
        
        path = set()
        visited = set()
    
        def dfs(course):
            if course in path:
                return False
            
            if course in visited:
                return True
            
            path.add(course)

            for prereq in dic[course]:
                if not dfs(prereq):
                    return False
            
            path.remove(course)
            visited.add(course)

            return True
        
        
        for course in range(numCourses):
            if not dfs(course):
                return False
        return True
