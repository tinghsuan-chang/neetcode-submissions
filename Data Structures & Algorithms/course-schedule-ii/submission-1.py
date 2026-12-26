class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        dic = defaultdict(list)
        for course, prereq in prerequisites:
            dic[course].append(prereq)

        visiting = set() # current path -- check if there is a cycle
        visited = set() # successful (fully explored) (courses)
        path = []

        def dfs(course):
            if course in visiting:
                return False
            
            if course in visited:
                return True
            
            visiting.add(course)
            for prereq in dic[course]:
                if not dfs(prereq):
                    return False
            
            visiting.remove(course)
            visited.add(course)
            path.append(course)
            return True
        
        for course in range(numCourses):
            if not dfs(course):
                return []
        
        return path

# Time: O(V+E), V: number of courses, E: number of prerequisite pairs
# Space: O(V+E)
