class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        # weighted adjacency list: {variable:[(neighbor, weight),...],...}
        graph = defaultdict(list)
        for i in range(len(equations)):
            n, d = equations[i][0], equations[i][1]
            graph[n].append((d, values[i]))
            graph[d].append((n, 1 / values[i]))
        
        
        def dfs(current, target, product):
            visited.add(current)
            for nb, wt in graph[current]:
                if nb == target:
                    return product * wt
                if nb not in visited:
                    result = dfs(nb, target, product * wt)
                    if result != -1:
                        return result
            return -1.0

        # evaluate each query
        res = []
        for i in range(len(queries)):
            current, target = queries[i][0], queries[i][1]

            # if the query has an unknown variable
            if (current not in graph) or (target not in graph):
                res.append(-1.0)
                continue
            
            # if numerator = denominator 
            if current == target:
                res.append(1.0)
                continue

            visited = set()
            res.append(dfs(current, target, 1))
    
        return res

        
